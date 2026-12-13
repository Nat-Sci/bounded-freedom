#!/usr/bin/env python3
"""Compare saved runs and check a live build with one read-only project probe."""

import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import statistics
import subprocess
import sys


class Gap(Exception):
    """A public, fixed diagnostic code. Never include input values or raw errors."""


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Gap("invalid_arguments")


def arguments(argv):
    parser = Parser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--source", action="append", type=Path, required=True)
    parser.add_argument("--before", required=True)
    parser.add_argument("--after", required=True)
    parser.add_argument("--metric", required=True, help="Duration field measured in seconds (*_s)")
    parser.add_argument("--repeats", required=True, type=int)
    parser.add_argument("--source-sha256", help="Canonical pair digest pinned at the measurement checkpoint")
    parser.add_argument("--expected-build", required=True)
    parser.add_argument("--probe", nargs=argparse.REMAINDER, required=True,
                        help="Approved read-only project checker and its arguments, last")
    args = parser.parse_args(argv)
    if (not args.before.strip() or not args.after.strip() or args.before == args.after
            or not args.expected_build.strip() or not args.probe or args.repeats < 1
            or (args.source_sha256 is not None and not re.fullmatch(r"[0-9a-f]{64}", args.source_sha256))
            or not re.fullmatch(r"[a-z][a-z0-9_]*_s", args.metric)):
        raise Gap("invalid_arguments")
    return args


def unique_keys(pairs):
    result = {}
    for name, value in pairs:
        if name in result:
            raise ValueError("duplicate key")
        result[name] = value
    return result


def load_pair(args):
    requested = (args.before, args.after)
    selected = {}
    for source in args.source:
        try:
            if not source.is_file():
                continue
            data = json.loads(source.read_bytes(), object_pairs_hook=unique_keys)
        except (OSError, ValueError, RecursionError):
            continue
        if isinstance(data, dict):
            if "baseline" in data and "candidate" in data:
                data = [data["baseline"], data["candidate"]]
            else:
                data = [data]
        if not isinstance(data, list):
            continue
        for record in data:
            if not isinstance(record, dict) or record.get("variant") not in requested:
                continue
            variant = record["variant"]
            if variant in selected and record != selected[variant]:
                raise Gap("conflicting_timing_sources")
            selected[variant] = record
    if len(selected) != 2:
        raise Gap("timing_pair_unavailable")
    return selected[args.before], selected[args.after]


def samples(record):
    rows = record.get("results")
    if not isinstance(rows, list) or not rows or record.get("conversion_started") is not False:
        raise Gap("invalid_timing_record")
    indexed = {}
    for row in rows:
        alias = row.get("alias") if isinstance(row, dict) else None
        if not isinstance(alias, str) or not alias.strip() or alias in indexed:
            raise Gap("invalid_sample_identity")
        indexed[alias] = row
    return indexed


def counts(row, keys):
    values = tuple(row.get(key) for key in keys)
    if any(type(value) is not int or value < 0 for value in values):
        raise Gap("invalid_selection_counts")
    return values


def durations(sample, metric, repeats):
    runs = sample.get("runs")
    if not isinstance(runs, list) or len(runs) != repeats + 1:
        raise Gap("incomplete_repeats")
    identity = counts(sample, ("visits", "series", "files"))
    signatures = set()
    by_pass = {}
    for row in runs:
        index = row.get("pass") if isinstance(row, dict) else None
        if type(index) is not int or index < 0 or index > repeats or index in by_pass:
            raise Gap("invalid_repeat_index")
        keys = (row.get("semantic"), row.get("cache_id"))
        if any(not isinstance(key, str) or not key.strip() for key in keys):
            raise Gap("missing_comparability_evidence")
        signatures.add(keys + counts(row, ("selected_series", "selected_files")))
        value = row.get(metric)
        if type(value) not in (float, int) or not math.isfinite(value) or value <= 0:
            raise Gap("invalid_duration")
        by_pass[index] = value
    if len(signatures) != 1:
        raise Gap("inconsistent_repeats")
    return (identity, signatures.pop()), [by_pass[i] for i in range(1, repeats + 1)]


def comparison(before, after):
    first, second = statistics.mean(before), statistics.mean(after)
    ratio = first / second
    if not math.isfinite(ratio):
        raise Gap("invalid_duration")
    return {"repeats_per_variant": len(before), "before_mean_s": first,
            "after_mean_s": second, "speedup": round(ratio, 6)}


def verify_timing(args):
    pair = load_pair(args)
    payload = json.dumps(pair, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    digest = hashlib.sha256(payload).hexdigest()
    if args.source_sha256 and digest != args.source_sha256:
        raise Gap("timing_source_changed")
    before, after = map(samples, pair)
    if before.keys() != after.keys():
        raise Gap("different_sample_sets")
    results = []
    all_before, all_after = [], []
    for alias, sample in before.items():
        base, first = durations(sample, args.metric, args.repeats)
        candidate, second = durations(after[alias], args.metric, args.repeats)
        if base != candidate:
            raise Gap("incomparable_samples")
        results.append(comparison(first, second))
        all_before.extend(first)
        all_after.extend(second)
    return {"status": "verified", "scope": "historical_repeats", "cold_excluded": True,
            "source_sha256": digest, "samples": results,
            "pooled": comparison(all_before, all_after)}


def verify_runtime(args):
    try:
        result = subprocess.run(args.probe, stdin=subprocess.DEVNULL, capture_output=True,
                                check=True, timeout=30)
        data = json.loads(result.stdout, object_pairs_hook=unique_keys)
    except subprocess.TimeoutExpired:
        raise Gap("runtime_timeout")
    except (OSError, ValueError, subprocess.CalledProcessError, RecursionError):
        raise Gap("runtime_probe_failed")
    if not isinstance(data, dict) or data.get("read_only") is not True:
        raise Gap("runtime_evidence_unavailable")
    if data.get("observed_build") != args.expected_build:
        raise Gap("runtime_build_mismatch")
    checks = data.get("checks")
    if not isinstance(checks, dict) or not {"artifacts", "process"}.issubset(checks):
        raise Gap("incomplete_runtime_checks")
    if any(value is not True for value in checks.values()):
        raise Gap("runtime_check_failed")
    return {"status": "verified", "scope": "live", "build_match": True,
            "artifacts": True, "process": True, "checks_passed": len(checks)}


def main(argv):
    try:
        args = arguments(argv)
    except Gap as error:
        print(json.dumps({"status": "REPAIR", "gaps": [str(error)]}))
        return 2
    receipt = {"status": "READY", "gaps": []}
    for name, check in (("timing", verify_timing), ("runtime", verify_runtime)):
        try:
            receipt[name] = check(args)
        except (Gap, ValueError, OverflowError, RecursionError) as error:
            receipt[name] = {"status": "unresolved"}
            receipt["gaps"].append(str(error) if isinstance(error, Gap) else "invalid_" + name)
    if receipt["gaps"]:
        receipt["status"] = "REPAIR"
    print(json.dumps(receipt, allow_nan=False))
    return int(bool(receipt["gaps"]))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
