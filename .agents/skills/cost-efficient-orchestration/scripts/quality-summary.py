#!/usr/bin/env python3
"""Summarize anonymous cohorts from stdin or a private local store. See quality.md."""

import hashlib
import json
import math
import os
import re
import secrets
import stat
import statistics
import sys
from pathlib import Path


INTEGER_MEASURES = ("chief_calls", "uncached_input", "chief_usage_events")
MEASURES = ("elapsed_s", *INTEGER_MEASURES, "cost")
ROW_FIELDS = {"case", "outcome", "rework", "review", "evidence", "days", "recurred", "reference_cost", *MEASURES}
UNITS = ("codex_credits", "api_short_usd")
ACCEPTED = ("first", "later")
STORE_FORMAT = "bounded-freedom-quality-cohort-v1"


def require(ok):
    if not ok:
        raise ValueError


def unique_object(pairs):
    row = dict(pairs)
    require(len(row) == len(pairs))
    return row


def ratio(values):
    observed = [v for v in values if v is not None]
    return fraction(sum(observed), len(observed))


def fraction(n, d):
    return {"count": n, "eligible": d, "rate": n / d if d else None}


def validate_row(row):
    require(isinstance(row, dict) and row.keys() <= ROW_FIELDS)
    case, outcome = row["case"], row["outcome"]
    require(type(case) is int and case > 0)
    require(outcome in (*ACCEPTED, "rejected", "pending"))
    rework = row.get("rework")
    require(rework is None or type(rework) is bool)
    require(not (rework and outcome == "first"))
    require(row.get("review") in (None, "finding", "clear", "pending"))
    evidence = row.get("evidence")
    if evidence is not None:
        require(isinstance(evidence, list) and len(evidence) == 2 and all(type(v) is int for v in evidence))
        require(0 <= evidence[0] <= evidence[1] and evidence[1] > 0)
    days, recurring = row.get("days"), row.get("recurred")
    require(days is None or (outcome in ACCEPTED and type(days) is int and days >= 0))
    require(recurring is None or (days is not None and type(recurring) is bool))
    if "reference_cost" in row:
        ref = row["reference_cost"]
        require(isinstance(ref, dict) and ref.keys() == {"rate_date", "coverage", *UNITS})
        require(re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ref["rate_date"]))
        require(ref["coverage"] in ("complete", "partial"))
        require(all(type(ref[k]) in (int, float) and math.isfinite(ref[k]) and ref[k] >= 0 for k in UNITS))
    for field in MEASURES:
        value = row.get(field)
        if value is not None:
            require(type(value) in (int, float) and math.isfinite(value) and value >= 0)
            require(field not in INTEGER_MEASURES or type(value) is int)


def summarize(rows, *, allow_empty=False):
    require(isinstance(rows, list) and (rows or allow_empty))
    seen = set()
    accepted = 0
    passed = required = evidence_tasks = accepted_gaps = 0
    first, repeat, repaired, useful = [], [], [], []
    measures = {field: [] for field in MEASURES}
    usage = {field: [] for field in MEASURES if field != "cost"}
    pending_uncached = 0
    for row in rows:
        validate_row(row)
        case, outcome = row["case"], row["outcome"]
        require(case not in seen)
        seen.add(case)
        if outcome != "pending":
            first.append(outcome == "first")
            repaired.append(row.get("rework"))
        ok = outcome in ACCEPTED
        accepted += ok
        review = row.get("review")
        if review in ("finding", "clear"):
            useful.append(review == "finding")
        if row.get("evidence") is not None:
            met, total = row["evidence"]
            evidence_tasks += 1
            if ok and met < total:
                accepted_gaps += 1
            passed += met
            required += total
        days, recurring = row.get("days"), row.get("recurred")
        if days is not None and days >= 7:
            repeat.append(recurring)
        for field, samples in measures.items():
            value = row.get(field)
            if field in usage and value is not None:
                usage[field].append(value)
                if field == "uncached_input" and outcome == "pending":
                    pending_uncached += 1
            if value is not None and (outcome != "pending" or field == "cost"):
                samples.append(value)

    recurrence = ratio(repeat)
    costs = measures.pop("cost")
    complete = len(costs) == len(first) == len(rows)
    refs = [row["reference_cost"] for row in rows if "reference_cost" in row]
    # Sum each standard price card separately. Never fill unobserved cases with zero.
    estimates = []
    for date in sorted({r["rate_date"] for r in refs}):
        group = [r for r in refs if r["rate_date"] == date]
        full = len(group) == len(rows) and all(r["coverage"] == "complete" for r in group)
        estimates.append(dict(rate_date=date, observed=len(group), coverage="complete" if full else "partial",
                              **{k: round(math.fsum(r[k] for r in group), 8) for k in UNITS}))
    return {
        "standard_estimates": estimates,
        "tasks": len(rows), "accepted": accepted, "pending": len(rows) - len(first),
        "first_pass": ratio(first), "same_defect_rework": ratio(repaired),
        "review_with_finding": ratio(useful), "recurrence_7d": recurrence,
        "followup_unknown_or_pending": accepted - recurrence["eligible"],
        "required_evidence": fraction(passed, required),
        "tasks_with_evidence_counts": evidence_tasks, "accepted_with_known_gaps": accepted_gaps,
        "cost_coverage": len(costs),
        "cost_per_acceptance": math.fsum(costs) / accepted if complete and accepted else None,
        "usage": {**{k: {"observed": len(v), "median": statistics.median(v) if v else None}
                     for k, v in usage.items()}, "pending_uncached_input_observed": pending_uncached},
        **{k: {"observed": len(v), "median": statistics.median(v) if v else None}
           for k, v in measures.items()},
    }


def encode(value):
    return json.dumps(value, allow_nan=False, sort_keys=True, separators=(",", ":"))


def cohort_key(args):
    require(isinstance(args, list) and all(isinstance(a, str) for a in args))
    kind, risk, version, adoption = args
    policy = Path(__file__).resolve().parent.parent / "model-routing.json"
    kinds = {"engineering", "research", "release", "audit", *json.loads(policy.read_text())["tasks"]}
    require(kind in kinds and risk in ("S1", "S2", "S3", "S4"))
    require(re.fullmatch(r"[0-9]+(?:\.[0-9]+)+", version) is not None)
    require(adoption in ("current", "refreshed", "stale", "mixed", "unknown"))
    return args


def follow_up(row, observation):
    require(isinstance(observation, dict) and observation.keys() == {"case", "days", "recurred"})
    require(type(observation["case"]) is int and observation["case"] == row["case"])
    days, recurring = observation["days"], observation["recurred"]
    require(row["outcome"] in ACCEPTED and type(days) is int and days >= 0 and type(recurring) is bool)
    previous_days, previous_recurrence = row.get("days"), row.get("recurred")
    if previous_days is not None:
        require(days >= previous_days)
        require(previous_recurrence is not True or recurring)
        require(previous_days < 7 or previous_recurrence is None or recurring == previous_recurrence)
    return row | observation


def private_owner(info):
    return info.st_uid == os.getuid() and not info.st_mode & 0o077


def filename_for(key):
    return "quality-" + hashlib.sha256(encode(key).encode()).hexdigest() + ".json"


def read_cases(directory, filename):
    try:
        fd = os.open(filename, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=directory)
    except FileNotFoundError:
        return None, {}
    with os.fdopen(fd, encoding="utf-8") as source:
        info = os.fstat(source.fileno())
        require(stat.S_ISREG(info.st_mode) and private_owner(info) and info.st_nlink == 1)
        store = json.load(source, object_pairs_hook=unique_object)
    require(isinstance(store, dict) and store.keys() == {"format", "cohort", "cases"})
    key = cohort_key(store["cohort"])
    require(store["format"] == STORE_FORMAT and filename == filename_for(key) and isinstance(store["cases"], dict))
    return key, store["cases"]


def stored_rows(cases):
    rows = {}
    for case, entry in cases.items():
        require(isinstance(entry, dict) and entry.keys() <= {"record", "follow_up"})
        row = entry["record"]
        validate_row(row)
        require(str(row["case"]) == case)
        rows[case] = follow_up(row, entry["follow_up"]) if "follow_up" in entry else row
    return rows


def write_cases(directory, filename, key, cases):
    data = encode({"format": STORE_FORMAT, "cohort": key, "cases": cases}) + "\n"
    temporary = "quality-new-" + secrets.token_hex(16)
    fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600, dir_fd=directory)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as output:
            output.write(data)
            output.flush()
            os.fsync(output.fileno())
        os.replace(temporary, filename, src_dir_fd=directory, dst_dir_fd=directory)
    except BaseException:
        os.unlink(temporary, dir_fd=directory)
        raise
    os.fsync(directory)


def persistent_result(command, key, payload):
    import fcntl

    directory_path = Path.home() / ".bounded-freedom"
    if command == "--record":
        directory_path.mkdir(mode=0o700, exist_ok=True)
    try:
        directory = os.open(directory_path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    except FileNotFoundError:
        require(command == "--summary")
        return {"cohorts": []} if not key else summarize([], allow_empty=True)
    try:
        require(private_owner(os.fstat(directory)))
        fcntl.flock(directory, fcntl.LOCK_SH if command == "--summary" else fcntl.LOCK_EX)
        if not key:
            cohorts = []
            for name in sorted(os.listdir(directory)):
                if re.fullmatch(r"quality-[a-f0-9]{64}\.json", name):
                    group, cases = read_cases(directory, name)
                    cohorts.append({"group": group, **summarize(list(stored_rows(cases).values()))})
            return {"cohorts": cohorts}
        filename = filename_for(key)
        _, cases = read_cases(directory, filename)
        rows = stored_rows(cases)
        if command == "--summary":
            return summarize(list(rows.values()), allow_empty=True)
        case = str(payload["case"])
        if command == "--record":
            if case in cases:
                require(encode(cases[case]["record"]) == encode(payload))
                return {"status": "unchanged"}
            cases[case] = {"record": payload}
            rows[case] = payload
            status = "recorded"
        else:
            updated = follow_up(rows[case], payload)
            if updated == rows[case]:
                return {"status": "unchanged"}
            cases[case]["follow_up"] = payload
            rows[case] = updated
            status = "updated"
        # Refuse a mutation if the resulting aggregate cannot be serialized.
        encode(summarize(list(rows.values())))
        write_cases(directory, filename, key, cases)
        return {"status": status}
    finally:
        os.close(directory)


def main(args, observations=None):
    if not args:
        return summarize(json.load(sys.stdin, object_pairs_hook=unique_object))
    command, *parts = args
    require(command in ("--record", "--summary", "--follow-up"))
    key = None if command == "--summary" and not parts else cohort_key(parts)
    payload = None
    if command != "--summary":
        payload = json.load(sys.stdin, object_pairs_hook=unique_object)
        if command == "--record":
            if observations is not None:
                require(isinstance(payload, dict) and "reference_cost" not in payload
                        and not payload.keys() & observations.keys())
                payload.update(observations)
            validate_row(payload)
        else:
            require(isinstance(payload, dict) and type(payload.get("case")) is int)
    return persistent_result(command, key, payload)


if __name__ == "__main__":
    try:
        print(encode(main(sys.argv[1:])))
    except (KeyError, ValueError, OverflowError, RecursionError, OSError, RuntimeError, ImportError):
        print(json.dumps({"error": "invalid_cohort"}))
        sys.exit(1)
