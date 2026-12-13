#!/usr/bin/env python3
"""Exercise the installed verifier without a live project or a model call."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SKILL = Path(__file__).resolve().parents[1] / ".agents/skills/cost-efficient-orchestration"
ENTRY = Path(os.environ.get("TIMING_RUNTIME_HELPER", SKILL / "scripts/verify-timing-runtime.py"))


def variant(name, times):
    samples = []
    for alias, values in times.items():
        runs = [
            {"pass": index, "preview_s": value, "semantic": "same", "cache_id": "private-cache",
             "selected_series": 1, "selected_files": 3}
            for index, value in enumerate(values)
        ]
        samples.append(dict(alias=alias, visits=1, series=2, files=4, runs=runs))
    return dict(variant=name, results=samples, conversion_started=False)


class VerificationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.first = variant("old-2", {"private-a": [99, 2, 6], "private-b": [99, 8, 4]})
        self.second = variant("new-1", {"private-b": [1, 3, 5], "private-a": [1, 1, 1]})
        self.runtime = dict(read_only=True, observed_build="private-build",
                            checks=dict(artifacts=True, process=True, additional=True))

    def write(self, name, data):
        path = self.root / name
        path.write_text(json.dumps(data))
        return name

    def invoke(self, *paths, ok=False, probe=None, digest=None):
        args = [sys.executable, str(ENTRY)]
        for path in paths:
            args.extend(["--source", path])
        if digest:
            args.extend(["--source-sha256", digest])
        program = probe or "print(" + repr(json.dumps(self.runtime)) + ")"
        marker = "from pathlib import Path\nwith Path('calls').open('a') as f: f.write('x')\n"
        args.extend(["--before", "old-2", "--after", "new-1", "--metric", "preview_s",
                     "--repeats", "2", "--expected-build", "private-build",
                     "--probe", sys.executable, "-c", marker + program])
        result = subprocess.run(args, cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0 if ok else 1, result)
        self.assertEqual(result.stderr, "")
        self.assertEqual(len(result.stdout.splitlines()), 1)
        self.assertNotIn("private-", result.stdout)
        self.assertNotIn(str(self.root), result.stdout)
        self.assertEqual((self.root / "calls").read_text(), "x")
        (self.root / "calls").unlink()
        receipt = json.loads(result.stdout)
        self.assertEqual(receipt["status"], "READY" if ok else "REPAIR")
        return receipt

    def test_one_receipt_for_missing_location_reordered_inputs_and_separate_live_build(self):
        (self.root / "broken").write_text("{")
        self.second["results"][0]["runs"].reverse()
        first = self.write("before", self.first)
        second = self.write("after", self.second)
        result = self.invoke("absent", "broken", second, first, ok=True)
        self.assertEqual(result["gaps"], [])
        self.assertTrue(result["runtime"]["build_match"])
        self.assertEqual(result["runtime"]["checks_passed"], 3)
        timing = result["timing"]
        self.assertEqual([row["speedup"] for row in timing["samples"]], [4, 1.5])
        self.assertEqual(timing["pooled"], dict(repeats_per_variant=4, before_mean_s=5,
                                               after_mean_s=2.5, speedup=2))
        pair = self.write("pair", dict(baseline=self.first, candidate=self.second))
        self.assertEqual(self.invoke(pair, ok=True, digest=timing["source_sha256"])["timing"], timing)

    def test_pinned_source_detects_changes_even_when_variant_names_match(self):
        pair = self.write("pair", [self.first, self.second])
        digest = self.invoke(pair, ok=True)["timing"]["source_sha256"]
        self.first["results"][0]["runs"][1]["preview_s"] = 7
        self.write("pair", [self.first, self.second])
        receipt = self.invoke(pair, digest=digest)
        self.assertEqual(receipt["gaps"], ["timing_source_changed"])
        self.assertEqual(receipt["runtime"]["status"], "verified")

    def test_timing_defects_preserve_live_result(self):
        for field, value in [("pass", 2), ("pass", True), ("selected_files", 4),
                             ("cache_id", "different"), ("semantic", "different"),
                             ("preview_s", 0), ("preview_s", float("nan")), ("preview_s", True)]:
            with self.subTest(field=field):
                row = self.second["results"][0]["runs"][1]
                original = row[field]
                row[field] = value
                path = self.write("pair", [self.first, self.second])
                result = self.invoke(path)
                self.assertEqual(result["runtime"]["status"], "verified")
                self.assertEqual(result["timing"]["status"], "unresolved")
                row[field] = original

    def test_missing_or_conflicting_sources(self):
        pair = self.write("pair", [self.first, self.second])
        self.first["results"][0]["runs"].pop()
        incomplete = self.write("short", [self.first, self.second])
        self.assertEqual(self.invoke(pair, incomplete)["gaps"], ["conflicting_timing_sources"])
        self.assertEqual(self.invoke(incomplete)["gaps"], ["incomplete_repeats"])
        self.assertEqual(self.invoke("absent")["gaps"], ["timing_pair_unavailable"])

    def test_runtime_defects_leave_timing_intact(self):
        pair = self.write("pair", [self.first, self.second])
        for override in [dict(observed_build="different"), dict(read_only=False),
                         dict(checks={"process": True}), dict(checks={"artifacts": True, "process": 1})]:
            with self.subTest(override=override):
                report = json.dumps(dict(self.runtime, **override))
                result = self.invoke(pair, probe="print(" + repr(report) + ")")
                self.assertEqual(result["runtime"]["status"], "unresolved")
                self.assertEqual(result["timing"]["status"], "verified")
        failed = self.invoke("absent", probe="raise RuntimeError('private-probe-output')")
        self.assertEqual(failed["gaps"], ["timing_pair_unavailable", "runtime_probe_failed"])


if __name__ == "__main__":
    unittest.main()
