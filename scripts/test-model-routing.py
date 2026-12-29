#!/usr/bin/env python3
"""Check current routes at the policy/configuration entry points, not historical data."""

import atexit
import hashlib
import json
import re
import shutil
import os
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / ".agents/skills/cost-efficient-orchestration"
POLICY = json.loads((SKILL / "model-routing.json").read_text())
# Exercise the preserved algorithm in a private copy with the pause marker absent.
_fixture = tempfile.TemporaryDirectory()
atexit.register(_fixture.cleanup)
_fixture_skill = Path(_fixture.name) / "skill"
shutil.copytree(SKILL, _fixture_skill)
(_fixture_skill / "PAUSED.md").unlink(missing_ok=True)
RESOLVER = _fixture_skill / "scripts/resolve-model-route.py"
ACTUAL_RESOLVER = Path(os.environ.get("MODEL_ROUTE_HELPER", SKILL / "scripts/resolve-model-route.py"))

LUNA = "gpt-6-luna"
TERRA = "gpt-6.1-terra"
SOL = "gpt-6.2-sol"
PREVIOUS_SOL = "gpt-6.1-sol"
ASTRA = "gpt-6.3-astra"
PREVIOUS_ASTRA = "gpt-6.2-astra"
EARLIER_ASTRA = "gpt-6-astra"
DESKTOP = [f"{model}/{effort}" for model in (TERRA, SOL, ASTRA) for effort in ("low", "medium", "high")]
CLI = [*DESKTOP, f"{LUNA}/low", f"{LUNA}/medium"]


def listed_model(slug, *efforts):
    return {
        "slug": slug,
        "visibility": "list",
        "supported_reasoning_levels": [{"effort": effort} for effort in efforts],
    }


class CurrentRoutingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = (SKILL / "host-model-routing.md").read_text()

    def test_implementation_loop_routes_and_ownership(self):
        for task, subtype in (("code-edit", "default"), ("code-edit", "fixed-transform"),
                              ("code-edit", "straightforward"), ("coordinated-build", "frozen-template"),
                              ("coordinated-build", "bounded-integration")):
            with self.subTest(task=task, subtype=subtype):
                args = (task, "--subtype", subtype)
                selected = self.route(*args, available=CLI)
                self.assertEqual((TERRA, "medium"), (selected["model"], selected["effort"]))
                self.assertEqual({"owner": "selected_worker", "return": "compact_evidence"}, selected["implementation_loop"])
                self.assertNotIn("implementation_loop", selected["launch"])
                fallback = self.route(*args, available=[f"{SOL}/medium"])
                self.assertEqual(SOL, fallback["model"])
                blocked = self.route(*args, available=[f"{LUNA}/medium", f"{ASTRA}/medium"], ok=False)
                self.assertNotIn("implementation_loop", blocked)
                rejected = self.route(*args, "--model", LUNA, available=CLI, ok=False)
                self.assertNotIn("implementation_loop", rejected)
                consultation = self.route(*args, "--frontier-approved", available=[f"{ASTRA}/medium"])
                self.assertNotIn("implementation_loop", consultation)

    def test_nonwriters_never_claim_implementation_loop(self):
        for task in ("inventory", "routine-review"):
            self.assertNotIn("implementation_loop", self.route(task))

    def test_research_entry_boundaries(self):
        scientific = {
            "evidence-review": "文献检索", "hypothesis-study-design": "研究设计",
            "mathematical-methods": "统计分析", "paper-code-reproduction": "论文复现",
            "research-software-lifecycle": "科研软件", "scientific-data-quality": "数据泄漏",
            "scientific-figure": "科研绘图", "scientific-writing": "科研写作",
            "scientific-results-audit": "科研结果审计",
        }
        entries = ROOT / ".agents/skills"
        self.assertEqual({path.relative_to(entries).parent.as_posix()
                          for path in entries.rglob("SKILL.md")}, set(scientific))
        bootstrap = (ROOT / "install/global-agents.md").read_text()
        self.assertIn("Git operations need no research Skill", bootstrap)
        readme = (ROOT / "README.md").read_text()
        for name, trigger in scientific.items():
            entry = (entries / name / "SKILL.md").read_text()
            self.assertEqual(bootstrap.count(f"`{name}`"), 1)
            self.assertIn(f"name: {name}\n", entry)
            self.assertIn(f"(.agents/skills/{name}/SKILL.md)", readme)
            self.assertRegex(entry, rf"(?m)^description: .*{trigger}")
            for active in (entry, bootstrap):
                self.assertNotRegex(active, r"(?i)gpt-[0-9]|resolve-model-route|codex-worker|TASK RESOURCE SNAPSHOT")
        for path in (ROOT / "AGENTS.md", ROOT / "install/global-agents.md"):
            text = path.read_text().lower()
            for phrase in ("substantial work and every code change", "chief decomposes, decides and accepts",
                           "one terra or sol coder or builder owns"):
                self.assertNotIn(phrase, text)

    def test_on_demand_research_references(self):
        entries = ROOT / ".agents/skills"
        bootstrap = (ROOT / "install/global-agents.md").read_text()
        owners = {
            "scientific-data-quality/references/neuroimaging.md":
                {"scientific-data-quality", "mathematical-methods", "scientific-figure"},
            "research-software-lifecycle/references/experiment-decisions.md":
                {"research-software-lifecycle", "hypothesis-study-design",
                 "paper-code-reproduction", "scientific-results-audit"},
            "scientific-figure/references/manuscript-review.md": {"scientific-figure"},
            "scientific-writing/references/latex-citations.md": {"scientific-writing"},
        }
        for relative, expected in owners.items():
            ref = entries / relative
            self.assertTrue(ref.is_file(), relative)
            self.assertNotIn(ref.name, bootstrap)
            linked = set()
            for entry in entries.glob("*/SKILL.md"):
                for path, anchor in re.findall(r"\]\(([^)#]+)(?:#([^)]*))?\)", entry.read_text()):
                    if (entry.parent / path).resolve() == ref:
                        linked.add(entry.parent.name)
                        if anchor:
                            headings = re.findall(r"^## (.+)$", ref.read_text(), re.MULTILINE)
                            self.assertIn(anchor, {h.lower().replace(" ", "-") for h in headings})
            self.assertEqual(linked, expected, relative)

    def test_prior_result_lookup(self):
        helper = ROOT / ".agents/skills/research-software-lifecycle/scripts/result-keys.py"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            work = root / "project"
            work.mkdir()
            summary = work / "summary.json"

            def lookup(*args, code=0):
                result = subprocess.run([sys.executable, str(helper), *args], cwd=work,
                                        capture_output=True, text=True)
                self.assertEqual(result.returncode, code)
                self.assertNotIn("private-value", result.stdout + result.stderr)
                return json.loads(result.stdout)

            summary.write_text(json.dumps({"arm": {"swap": 1}, "paired": {"swap": 1},
                                           "rows": [{"swap": "private-value"}]}))
            original = summary.read_bytes()
            digest = hashlib.sha256(original).hexdigest()
            self.assertEqual(lookup(summary.name, "swap")["paths"], [["arm", "swap"], ["paired", "swap"]])
            self.assertEqual(lookup(summary.name, "PAIRED", "swap", "--sha256", digest)["paths"],
                             [["paired", "swap"]])
            self.assertEqual(lookup(summary.name, "rows", "swap", code=1)["status"], "no_key_match")
            self.assertEqual(summary.read_bytes(), original)
            summary.write_text(json.dumps({f"swap{i}": i for i in range(20)}))
            self.assertTrue(lookup(summary.name, "swap")["truncated"])
            self.assertEqual(lookup(summary.name, "swap", "--sha256", digest, code=1)["status"],
                             "digest_mismatch")
            for data in ('{"swap":1,"swap":2}', '{"swap":NaN}', '[]', '{'):
                summary.write_text(data)
                self.assertEqual(lookup(summary.name, "swap", code=1)["status"], "unverified")
            outside = root / "outside.json"
            outside.write_text('{"swap":1}')
            (work / "link.json").symlink_to(outside)
            for path in ("link.json", "../outside.json", str(outside), "missing.json"):
                self.assertEqual(lookup(path, "swap", code=1)["status"], "unverified")

    def test_actual_entry_points_are_paused_before_catalog_access(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            stub = root / "codex"
            stub.write_text("#!/bin/sh\ntouch \"$STUB_CALLED\"\nexit 3\n")
            stub.chmod(0o755)
            env = dict(os.environ, PATH=directory + os.pathsep + os.environ["PATH"],
                       STUB_CALLED=str(root / "called"))
            for script, args in ((ACTUAL_RESOLVER, ["inventory", "--surface", "app-worker", "--available", "gpt-6.1-terra/low"]),
                                 (ACTUAL_RESOLVER, ["inventory", "--surface", "cli", "--cli-catalog", str(root / "missing")]),
                                 (ACTUAL_RESOLVER.with_name("codex-worker.py"), ["inventory"]),
                                 (ACTUAL_RESOLVER.with_name("codex-worker.py"), ["inventory", "--run", "--risk", "S1"])):
                result = subprocess.run([sys.executable, str(script), *args], env=env, text=True, capture_output=True)
                self.assertNotEqual(0, result.returncode)
                self.assertEqual({"status": "blocked", "reason": "model_selection_paused"}, json.loads(result.stdout))
                self.assertFalse((root / "called").exists())
            identity = subprocess.run([sys.executable, str(ACTUAL_RESOLVER.with_name("codex-worker.py")),
                                       "--check", "invalid"], env=env, text=True, capture_output=True)
            self.assertEqual("invalid_request_or_unavailable", json.loads(identity.stdout)["reason"])
            self.assertFalse((root / "called").exists())

    def route(self, task, *args, surface="app-worker", available=DESKTOP, stdin=None, ok=True):
        with tempfile.TemporaryDirectory() as cwd:
            cmd = [sys.executable, str(RESOLVER), task, "--surface", surface, *args]
            if available is not None:
                cmd += ["--available", *available]
            run = subprocess.run(cmd, cwd=cwd, input=stdin, capture_output=True, text=True)
        self.assertEqual(0 if ok else 1, run.returncode, run.stderr)
        self.assertEqual("", run.stderr)
        result = json.loads(run.stdout)
        self.assertTrue(result["plan"])
        self.assertEqual(surface, result["surface"])
        self.assertEqual(task, result["task"])
        self.assertEqual(ok, result["status"] == "selected")
        return result

    def assert_route(self, result, role, lane, model, effort):
        self.assertEqual((role, lane, model, effort),
                         tuple(result[key] for key in ("role", "lane", "model", "effort")))
        if result["surface"] == "app-worker":
            self.assertEqual(dict(agent_type=role, model=model, reasoning_effort=effort,
                                  fork_turns="none"), result["launch"])
        else:
            self.assertNotIn("launch", result)

    def test_exact_pairs_are_bound_on_each_surface(self):
        desktop = self.route("inventory")
        self.assert_route(desktop, "Scout", "mechanical", TERRA, "low")
        self.assertEqual({"preferred_model": LUNA, "reasons": ["pair_not_advertised"]}, desktop["fallback"])
        cli = self.route("inventory", surface="cli", available=CLI)
        self.assert_route(cli, "Scout", "mechanical", LUNA, "low")
        self.assertIsNone(cli["fallback"])
        self.assert_route(self.route("inventory", available=[f"{TERRA}/medium", f"{SOL}/low"]),
                          "Scout", "mechanical", SOL, "low")

    def test_light_scout_uses_luna_then_terra_on_the_desktop_surface(self):
        for task, effort in (("inventory", "low"), ("evidence-map", "medium"), ("code-map", "medium")):
            with self.subTest(task=task):
                pairs = [f"{SOL}/{effort}", f"{TERRA}/{effort}", f"{LUNA}/{effort}"]
                self.assert_route(self.route(task, available=pairs), "Scout", "mechanical", LUNA, effort)
                fallback = self.route(task, "--exclude", f"{LUNA}/{effort}", available=pairs)
                self.assert_route(fallback, "Scout", "mechanical", TERRA, effort)
                self.assertEqual(LUNA, fallback["fallback"]["preferred_model"])

    def test_task_and_subtype_select_fit_before_availability(self):
        cases = [
            ("evidence-map", "default", "Scout", "mechanical", TERRA, "medium"),
            ("code-map", "default", "Scout", "mechanical", TERRA, "medium"),
            ("code-map", "bounded-trace", "Scout", "grounded", TERRA, "medium"),
            ("code-map", "interacting", "Scout", "balanced", SOL, "medium"),
            ("system-map", "default", "Scout", "balanced", SOL, "medium"),
            ("bounded-synthesis", "visual", "Scout", "grounded", TERRA, "medium"),
            ("bounded-synthesis", "interdependent", "Scout", "balanced", SOL, "medium"),
            ("code-edit", "default", "Coder", "grounded", TERRA, "medium"),
            ("code-edit", "fixed-transform", "Coder", "grounded", TERRA, "medium"),
            ("code-edit", "straightforward", "Coder", "grounded", TERRA, "medium"),
            ("code-edit", "interdependent", "Coder", "balanced", SOL, "medium"),
            ("code-edit", "invariant-sensitive", "Coder", "balanced", SOL, "medium"),
            ("code-edit", "interacting-invariants", "Coder", "strong", SOL, "high"),
            ("coordinated-build", "frozen-template", "Builder", "grounded", TERRA, "medium"),
            ("coordinated-build", "bounded-integration", "Builder", "grounded", TERRA, "medium"),
            ("coordinated-build", "default", "Builder", "balanced", SOL, "medium"),
            ("coordinated-build", "stateful-recovery", "Builder", "strong", SOL, "high"),
        ]
        for task, subtype, *expected in cases:
            with self.subTest(task=task, subtype=subtype):
                self.assert_route(self.route(task, "--subtype", subtype), *expected)

    def test_separable_work_before_stronger_routes(self):
        for task, subtype, model in (("code-edit", "straightforward", TERRA),
                                     ("coordinated-build", "frozen-template", TERRA),
                                     ("code-map", "bounded-trace", TERRA),
                                     ("coordinated-build", "bounded-integration", TERRA)):
            self.assertEqual(model, self.route(task, "--subtype", subtype, available=CLI)["model"])
        self.assertNotIn("launch", self.route("code-edit", available=[], ok=False))

    def test_quality_routes_require_the_exact_effort(self):
        for task, subtype, role in (("code-edit", "complex-algorithm", "Coder"),
                                    ("coordinated-build", "cross-module", "Builder"),
                                    ("bounded-synthesis", "mathematical-trace", "Scout")):
            with self.subTest(task=task):
                self.assert_route(self.route(task, "--subtype", subtype), role, "strong", SOL, "high")
                self.route(task, "--subtype", subtype, available=[f"{SOL}/medium"], ok=False)

    def test_review_focus_is_not_an_automatic_upgrade(self):
        catalog = [f"{SOL}/high", f"{SOL}/max", f"{ASTRA}/medium"]
        for task in ("routine-review", "consequential-review"):
            self.assert_route(self.route(task, available=catalog), "Reviewer", "review", SOL, "high")
            for focus in ("method", "counterexample"):
                with self.subTest(task=task, focus=focus):
                    args = (task, "--subtype", focus)
                    denied = self.route(*args, available=catalog, ok=False)
                    self.assertEqual("review_depth_approval_required", denied["reason"])
                    deep = self.route(*args, "--depth-approved", available=catalog)
                    self.assert_route(deep, "Reviewer", "review-depth", SOL, "max")
                    self.assertEqual(focus, deep["subtype"])
                    self.route(*args, "--depth-approved", available=[f"{SOL}/high"], ok=False)
                    self.route(*args, "--depth-approved", "--effort", "high", available=catalog, ok=False)
                    self.route(*args, "--depth-approved", "--effort", "ultra",
                               available=[f"{SOL}/ultra"], ok=False)
                    for flags in ([], ["--depth-approved"]):
                        blocked = self.route(*args, "--frontier-approved", "--review-shortfall",
                                             *flags, available=catalog, ok=False)
                        self.assertEqual("separate_frontier_consultation_required", blocked["reason"])
                        self.assertIsNone(blocked["model"])
            separate = self.route(task, "--frontier-approved", "--review-shortfall", available=catalog)
            self.assert_route(separate, "Reviewer", "frontier", ASTRA, "medium")

    def test_missing_empty_and_wrong_effort_fail_closed(self):
        cases = [(None, "unknown", "missing_launch_evidence"),
                 ([], "unavailable", "empty_launch_catalog"),
                 ([f"{SOL}/low", f"{ASTRA}/medium"], "unavailable", "no_advertised_pair")]
        for catalog, status, reason in cases:
            with self.subTest(status=status, reason=reason):
                result = self.route("coordinated-build", available=catalog, ok=False)
                self.assertEqual((status, reason), (result["status"], result["reason"]))
                self.assertIsNone(result["model"])

    def test_exclusions_and_explicit_model_keep_exact_pair(self):
        eligible = [f"{LUNA}/low", f"{TERRA}/low", f"{SOL}/low"]
        result = self.route("inventory", "--exclude", f"{LUNA}/low", surface="cli", available=eligible)
        self.assertEqual(TERRA, result["model"])
        self.assertEqual(["pair_excluded"], result["fallback"]["reasons"])
        result = self.route("inventory", "--model", SOL, surface="cli", available=eligible)
        self.assertEqual(SOL, result["model"])
        self.assertEqual("explicit_model", result["reason"])
        self.assertIsNone(result["fallback"])
        result = self.route("inventory", "--model", LUNA, "--exclude", f"{LUNA}/low",
                            surface="cli", available=eligible, ok=False)
        self.assertEqual("requested_pair_excluded", result["reason"])

    def test_prior_sol_fallback_keeps_ordinary_effort(self):
        for subtype, lane, effort in (("default", "balanced", "medium"), ("stateful-recovery", "strong", "high")):
            with self.subTest(subtype=subtype):
                current, prior = f"{SOL}/{effort}", f"{PREVIOUS_SOL}/{effort}"
                result = self.route("coordinated-build", "--subtype", subtype, available=[prior])
                self.assert_route(result, "Builder", lane, PREVIOUS_SOL, effort)
                self.assertEqual(["pair_not_advertised"], result["fallback"]["reasons"])
                result = self.route("coordinated-build", "--subtype", subtype, available=[prior, current])
                self.assertEqual(SOL, result["model"])
                blocked = self.route("coordinated-build", "--subtype", subtype, "--exclude", current,
                                     available=[prior, current])
                self.assertEqual(PREVIOUS_SOL, blocked["model"])
                self.assertEqual(["pair_excluded"], blocked["fallback"]["reasons"])
                self.route("coordinated-build", "--subtype", subtype, "--model", SOL,
                           "--exclude", current, available=[prior, current], ok=False)
                self.route("coordinated-build", "--subtype", subtype,
                           available=[f"{PREVIOUS_SOL}/low", f"{TERRA}/{effort}", f"{ASTRA}/{effort}"], ok=False)

        for task, effort in (("inventory", "low"), ("bounded-synthesis", "medium")):
            with self.subTest(task=task):
                result = self.route(task, available=[f"{PREVIOUS_SOL}/{effort}", f"{TERRA}/{effort}"])
                self.assertEqual(TERRA, result["model"])
                result = self.route(task, available=[f"{PREVIOUS_SOL}/{effort}"])
                self.assertEqual(PREVIOUS_SOL, result["model"])

    def test_cli_catalog_file_and_stdin(self):
        hidden = dict(listed_model(SOL, "medium"), visibility="hide")
        inferred = dict(listed_model(SOL), default_reasoning_level="medium")
        malformed = dict(listed_model(SOL), supported_reasoning_levels=[None, "medium", {"effort": []}])
        snapshot = json.dumps({"models": [hidden, inferred, malformed, listed_model(PREVIOUS_SOL, "medium")]})
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "snapshot.json"
            path.write_text(snapshot)
            from_file = self.route("coordinated-build", "--cli-catalog", str(path), surface="cli", available=None)
        from_stdin = self.route("coordinated-build", "--cli-catalog", "-", surface="cli", available=None,
                                stdin=snapshot)
        self.assertEqual(from_file, from_stdin)
        self.assert_route(from_file, "Builder", "balanced", PREVIOUS_SOL, "medium")
        self.assertEqual("supplied_cli_catalog", from_file["evidence"])

    def test_catalog_rejects_invalid_or_unbindable_evidence(self):
        for content, reason in (('{"models": [', "invalid_cli_catalog"),
                                ('{"models": {}}', "invalid_cli_catalog"),
                                ('{"models": []}', "empty_launch_catalog"),
                                ('{"models": [{"slug": "gpt-6.2-sol", "supported_reasoning_levels": [{"effort": "medium"}]}]}',
                                 "empty_launch_catalog")):
            with self.subTest(reason=reason):
                result = self.route("coordinated-build", "--cli-catalog", "-", surface="cli", available=None,
                                    stdin=content, ok=False)
                self.assertEqual(reason, result["reason"])
                self.assertIsNone(result["model"])

        with tempfile.TemporaryDirectory() as directory:
            private = Path(directory) / "private-profile"
            result = self.route("coordinated-build", "--cli-catalog", str(private),
                                surface="cli", available=None, ok=False)
        self.assertEqual("cli_catalog_unreadable", result["reason"])
        self.assertNotIn(str(private), json.dumps(result))

    def test_catalog_is_cli_only_and_excludes_exact_pair_input(self):
        for args, expected in (
            (["--surface", "app-worker", "--cli-catalog", "-"], "--cli-catalog requires --surface cli"),
            (["--surface", "cli", "--cli-catalog", "-", "--available"], "not allowed with argument"),
        ):
            with self.subTest(args=args):
                run = subprocess.run([sys.executable, str(RESOLVER), "inventory", *args],
                                     capture_output=True, text=True)
                self.assertEqual(2, run.returncode)
                self.assertIn(expected, run.stderr)
                self.assertEqual("", run.stdout)

    def test_review_floor_and_explicit_same_family_fallback(self):
        for task in ("routine-review", "consequential-review"):
            with self.subTest(task=task):
                self.assert_route(self.route(task), "Reviewer", "review", SOL, "high")
                result = self.route(task, available=[f"{SOL}/medium", f"{PREVIOUS_SOL}/high", f"{TERRA}/high"])
                self.assert_route(result, "Reviewer", "review", PREVIOUS_SOL, "high")
                self.assertEqual(SOL, result["fallback"]["preferred_model"])
                self.route(task, available=[f"{SOL}/medium", f"{TERRA}/high"], ok=False)
                self.route(task, "--effort", "medium", "--depth-approved", ok=False)
                catalog = [f"{SOL}/high", f"{PREVIOUS_SOL}/high"]
                result = self.route(task, "--model", PREVIOUS_SOL, available=catalog)
                self.assert_route(result, "Reviewer", "review", PREVIOUS_SOL, "high")
                self.assertEqual("explicit_model", result["reason"])
                self.assertIsNone(result["fallback"])
                denied = self.route(task, "--model", PREVIOUS_SOL, "--exclude", f"{PREVIOUS_SOL}/high",
                                    available=catalog, ok=False)
                self.assertEqual("requested_pair_excluded", denied["reason"])
                result = self.route(task, "--exclude", f"{SOL}/high", available=catalog)
                self.assertEqual(["pair_excluded"], result["fallback"]["reasons"])
                self.route(task, "--effort", "max", "--depth-approved",
                           available=[f"{PREVIOUS_SOL}/max"], ok=False)

    def test_frontier_requires_admission_and_review_shortfall(self):
        catalog = [f"{ASTRA}/medium", f"{PREVIOUS_ASTRA}/medium"]
        self.route("coordinated-build", "--model", ASTRA, available=catalog, ok=False)
        self.route("coordinated-build", "--exclude", f"{SOL}/medium",
                   available=[*catalog, f"{SOL}/medium"], ok=False)
        self.assert_route(self.route("coordinated-build", "--frontier-approved", available=catalog),
                          "Builder", "frontier", ASTRA, "medium")
        fallback = self.route("coordinated-build", "--frontier-approved", available=catalog[1:])
        self.assert_route(fallback, "Builder", "frontier", PREVIOUS_ASTRA, "medium")
        self.assertEqual(ASTRA, fallback["fallback"]["preferred_model"])
        blocked = self.route("consequential-review", "--frontier-approved", ok=False)
        self.assertEqual("independent_review_shortfall_required", blocked["reason"])
        self.assert_route(self.route("consequential-review", "--frontier-approved", "--review-shortfall"),
                          "Reviewer", "frontier", ASTRA, "medium")

    def test_astra_choice_is_scoped_to_approved_workers(self):
        catalog = [f"{model}/medium" for model in (EARLIER_ASTRA, PREVIOUS_ASTRA, ASTRA, SOL)]
        self.assert_route(self.route("coordinated-build", available=catalog),
                          "Builder", "balanced", SOL, "medium")
        self.assert_route(self.route("coordinated-build", "--frontier-approved", available=catalog),
                          "Builder", "frontier", ASTRA, "medium")
        self.assert_route(self.route("coordinated-build", "--frontier-approved",
                                     available=catalog[:1]),
                          "Builder", "frontier", EARLIER_ASTRA, "medium")
        self.route("routine-review", "--frontier-approved", available=catalog, ok=False)
        self.route("coordinated-build", "--frontier-approved", "--effort", "max",
                   available=[f"{ASTRA}/max"], ok=False)
        self.assert_route(self.route("coordinated-build", "--frontier-approved", "--depth-approved",
                                     "--effort", "max", available=[f"{ASTRA}/max"]),
                          "Builder", "frontier", ASTRA, "max")

    def test_persistent_catalog_entry_never_selects_itself(self):
        catalog = [f"{ASTRA}/persistent", f"{ASTRA}/medium", f"{SOL}/medium"]
        self.assert_route(self.route("coordinated-build", available=catalog),
                          "Builder", "balanced", SOL, "medium")
        self.route("coordinated-build", "--effort", "persistent", "--depth-approved",
                   available=catalog, ok=False)
        self.route("coordinated-build", "--frontier-approved", "--effort", "persistent",
                   available=catalog, ok=False)
        self.assert_route(self.route("coordinated-build", "--frontier-approved", "--depth-approved",
                                     "--effort", "persistent", available=catalog),
                          "Builder", "frontier", ASTRA, "persistent")

    def test_explicit_depth_requires_approval_and_host_support(self):
        available = [f"{TERRA}/medium", f"{TERRA}/max", f"{LUNA}/max"]
        self.route("inventory", "--effort", "max", available=available, ok=False)
        self.assert_route(self.route("inventory", "--effort", "max", "--depth-approved", available=available),
                          "Scout", "grounded", TERRA, "max")
        self.route("inventory", "--effort", "ultra", "--depth-approved", available=available, ok=False)

    def test_managed_defaults_and_role_permissions(self):
        project = tomllib.loads((ROOT / ".codex/config.toml").read_text())
        installed = tomllib.loads((ROOT / "install/agents-config.toml").read_text())
        self.assertEqual(project, installed)
        agents = project["agents"]
        self.assertNotIn("default_subagent_model", agents)
        self.assertNotIn("default_subagent_reasoning_effort", agents)
        self.assertEqual(4, agents["max_concurrent_threads_per_session"])
        self.assertEqual(1, agents["max_depth"])
        manifest = (ROOT / "install/codex-role-files.txt").read_text().splitlines()
        role_files = {line for line in manifest if line and not line.startswith("#")}
        expected = {
            "scout.toml": "read-only",
            "reviewer.toml": "read-only",
            "coder.toml": "workspace-write",
            "builder.toml": "workspace-write",
        }
        self.assertEqual(set(expected), role_files)
        for filename, sandbox in expected.items():
            with self.subTest(role=filename):
                role = tomllib.loads((ROOT / ".codex/agents" / filename).read_text())
                self.assertNotIn("model", role)
                self.assertNotIn("model_reasoning_effort", role)
                self.assertEqual(sandbox, role["sandbox_mode"])
                self.assertNotRegex(role.get("developer_instructions", "").lower(), r"(?:must|required to) (?:use|select|run) (?:a )?(?:model|gpt)")

    def test_balanced_sol_does_not_trigger_family_gate(self):
        gate = self.text.split("## Capability gates\n", 1)[1].split("\n## ", 1)[0]
        self.assertRegex(gate, r"Before non-review strong or frontier execution")
        self.assertNotRegex(gate, r"Before non-review (?:Sol|GPT-6\.1 Sol)")
        self.assertIn("Sol/medium is balanced", gate)

    def test_sol_entry_is_explicit_and_does_not_set_the_primary(self):
        self.assertNotIn("chief", POLICY)
        self.assertEqual([SOL, "max"], POLICY["sol_entry"])
        model, effort = POLICY["sol_entry"]
        self.assertIn(f"`model: {model}`, `thinking: {effort}`", self.text)

    def test_release_version_is_synchronized(self):
        version = (ROOT / "VERSION").read_text().strip()
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
        self.assertIn(f"Current package: **v{version} ", (ROOT / "README.md").read_text())


class WorkerLaunchTests(unittest.TestCase):
    def test_cli_plan_guards_single_launch_and_unverified_return(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cli = root / "codex"
            cli.write_text('''#!/usr/bin/env python3
import hashlib, json, os, sys
from pathlib import Path
if sys.argv[1:] == ["debug", "models"]:
    print(os.environ["CATALOG"])
    sys.exit()
assert sys.argv[1:] == ["exec", "--json", "--sandbox", "read-only", "-c", 'approval_policy="never"',
                        "--model", "gpt-6-luna", "-c", 'model_reasoning_effort="low"', "-"]
assert "--check gpt-6-luna/low" in sys.stdin.read()
mode = os.environ["MODE"]
with Path("count").open("a") as f:
    f.write("*")
def emit(kind, **body):
    print(json.dumps(dict(type=kind, **body)))
emit("thread.started", thread_id=mode)
emit("turn.started")
gate = dict(status="verified", pair="gpt-6-luna/low", binding=hashlib.sha256(mode.encode()).hexdigest())
if mode == "wrong":
    gate["pair"] = "gpt-6-luna/medium"
emit("item.completed", item=dict(type="command_execution", exit_code=0, aggregated_output=json.dumps(gate)))
emit("item.completed", item=dict(type="agent_message", text="scoped finding"))
emit("turn.completed", usage=dict(input_tokens=9, cached_input_tokens=3, output_tokens=5, reasoning_output_tokens=1))
if mode == "duplicate":
    emit("turn.completed", usage=dict(input_tokens=900))
''')
            cli.chmod(0o700)
            catalog = json.dumps({"models": [listed_model(LUNA, "low"), listed_model(TERRA, "medium"),
                                             listed_model(SOL, "high")]})
            def call(*args, mode="ok", ok=False):
                env = dict(os.environ, PATH=tmp + os.pathsep + os.environ["PATH"], HOME=tmp,
                           CODEX_THREAD_ID="parent", CATALOG=catalog, MODE=mode)
                proc = subprocess.run([sys.executable, RESOLVER.with_name("codex-worker.py"), *args], env=env,
                                      cwd=tmp, input="private ticket", text=True, capture_output=True)
                self.assertEqual(proc.returncode, int(not ok), proc.stderr)
                self.assertNotIn("private ticket", proc.stdout)
                return json.loads(proc.stdout)
            self.assertTrue(call("inventory", ok=True)["plan"])
            call("code-edit", "--run", "--risk", "S1")
            call("inventory", "--run")
            call("routine-review", "--run", "--risk", "S3")
            self.assertFalse((root / "count").exists())
            args = ("inventory", "--run", "--risk", "S1")
            result = call(*args, ok=True)
            self.assertEqual(result["actual"], f"{LUNA}/low")
            self.assertEqual(result["result"], "scoped finding")
            self.assertTrue(result["recorded"])
            wrong = call(*args, mode="wrong")
            self.assertNotIn("result", wrong)
            self.assertEqual("unknown/unknown", wrong["actual"])
            self.assertEqual(14, wrong["usage"]["total_tokens"])
            self.assertIsNone(call(*args, mode="duplicate")["usage"]["total_tokens"])
            self.assertEqual("***", (root / "count").read_text())
            for record in (root / ".bounded-freedom").glob("worker-*.json"):
                self.assertEqual(0o600, record.stat().st_mode & 0o777)
                self.assertEqual({"role", "pair", "start_ms", "complete_ms", "usage"},
                                 json.loads(record.read_text()).keys())


class BatchChecks(unittest.TestCase):
    def test_one_receipt_stop_on_failure_and_validate_before_launch(self):
        with tempfile.TemporaryDirectory() as root:
            script = RESOLVER.with_name("check-batch.py")
            def check(rows, status):
                p = subprocess.run([sys.executable, str(script)], cwd=root, text=True,
                                   capture_output=True, input=json.dumps(rows), timeout=10)
                self.assertEqual(p.returncode, int(status != "READY"))
                self.assertEqual(p.stderr, "")
                self.assertNotIn("private-sentinel", p.stdout)
                self.assertEqual(1, len(p.stdout.splitlines()))
                data = json.loads(p.stdout)
                self.assertEqual(status, data["status"])
                return data

            ok = [sys.executable, "-c", "print('private-sentinel')"]
            fail = [sys.executable, "-c", "raise SystemExit(4)"]
            later = [sys.executable, "-c", "open('unexpected', 'w').close()"]
            self.assertEqual(2, check([ok, ok], "READY")["passed"])
            self.assertEqual(2, check([ok, fail, later], "REPAIR")["check"])
            for rows in ([], [later, "invalid"], [later, ["bad\0arg"]], [["no-private-sentinel"], later]):
                check(rows, "DECISION")
            self.assertFalse((Path(root) / "unexpected").exists())


class QualitySummaryTests(unittest.TestCase):
    COHORT = ("code-edit", "S1", "0.11.0", "current")

    def setUp(self):
        home = tempfile.TemporaryDirectory()
        self.addCleanup(home.cleanup)
        self.home = Path(home.name)
        self.store = self.home / ".bounded-freedom"

    def report(self, rows=None, *args, valid=True):
        run = subprocess.run([sys.executable, str(RESOLVER.with_name("quality-summary.py")), *args],
                             input=json.dumps(rows) if not isinstance(rows, str) else rows,
                             capture_output=True, text=True, timeout=10, env=dict(os.environ, HOME=str(self.home)))
        self.assertEqual(0 if valid else 1, run.returncode, run.stderr)
        self.assertEqual("", run.stderr)
        self.assertEqual(1, len(run.stdout.splitlines()))
        result = json.loads(run.stdout)
        if not valid:
            self.assertEqual({"error": "invalid_cohort"}, result)
        return result

    def test_independent_denominators_and_followup(self):
        result = self.report([
            dict(case=1, outcome="first", review="clear", rework=False, days=7, recurred=True,
                 evidence=[2, 2], chief_calls=4, cost=1, uncached_input=100, chief_usage_events=2),
            dict(case=2, outcome="later", review="finding", rework=True, days=6, recurred=False,
                 evidence=[1, 2], chief_calls=6, cost=3, uncached_input=0),
            dict(case=3, outcome="rejected", review="pending", evidence=[0, 1], cost=2),
            dict(case=4, outcome="pending", chief_calls=80, cost=0, uncached_input=500, chief_usage_events=4)])
        self.assertEqual(1 / 3, result["first_pass"]["rate"])
        self.assertEqual(0.5, result["same_defect_rework"]["rate"])
        self.assertEqual(0.5, result["review_with_finding"]["rate"])
        self.assertEqual(1, result["recurrence_7d"]["rate"])
        self.assertEqual(1, result["followup_unknown_or_pending"])
        self.assertEqual(3 / 5, result["required_evidence"]["rate"])
        self.assertEqual(1, result["accepted_with_known_gaps"])
        self.assertEqual(5, result["chief_calls"]["median"])
        self.assertEqual({"observed": 2, "median": 50}, result["uncached_input"])
        self.assertEqual({"observed": 1, "median": 2}, result["chief_usage_events"])
        self.assertEqual({"elapsed_s": {"observed": 0, "median": None},
                          "chief_calls": {"observed": 3, "median": 6},
                          "uncached_input": {"observed": 3, "median": 100},
                          "chief_usage_events": {"observed": 2, "median": 3},
                          "pending_uncached_input_observed": 1}, result["usage"])
        self.assertEqual(4, result["cost_coverage"])
        self.assertIsNone(result["cost_per_acceptance"])

    def test_priced_subtotals_include_pending_and_do_not_mix_rate_dates_or_actual_costs(self):
        ref = dict(rate_date="2026-12-17", coverage="complete", codex_credits=5, api_short_usd=.2)
        rows = [dict(case=1, outcome="first", reference_cost=ref),
                dict(case=2, outcome="pending", reference_cost=ref)]
        result = self.report(rows)
        self.assertIsNone(result["cost_per_acceptance"])
        self.assertEqual([dict(ref, observed=2, codex_credits=10, api_short_usd=.4)], result["standard_estimates"])
        rows.append(dict(case=3, outcome="rejected", reference_cost=dict(ref, rate_date="2026-12-18")))
        self.assertEqual(["partial", "partial"], [r["coverage"] for r in self.report(rows)["standard_estimates"]])
        self.report([dict(rows[0], reference_cost=dict(ref, prompt="secret"))], valid=False)

    def test_cost_needs_all_resolved_attempts_and_unknown_is_not_zero(self):
        rows = [dict(case=1, outcome="later", cost=0, elapsed_s=0), dict(case=2, outcome="rejected")]
        r = self.report(rows)
        self.assertIsNone(r["cost_per_acceptance"])
        self.assertIsNone(r["recurrence_7d"]["rate"])
        self.assertIsNone(r["review_with_finding"]["rate"])
        self.assertEqual(0, r["elapsed_s"]["median"])
        self.assertEqual({"observed": 1, "median": 0}, r["usage"]["elapsed_s"])
        self.assertEqual({"observed": 0, "median": None}, r["usage"]["chief_calls"])
        rows[1]["cost"] = 5
        self.assertEqual(5, self.report(rows)["cost_per_acceptance"])

    def test_invalid_or_identifying_data_is_rejected_without_echo(self):
        row = dict(case=1, outcome="first")
        for other in ([], [row, row], [dict(row, rework=True)], [dict(row, cost=float("nan"))],
                      [dict(row, evidence=[2, 1])], [dict(row, case=True)],
                      [dict(row, uncached_input=-1)], [dict(row, uncached_input=7.0)],
                      [dict(row, chief_usage_events=True)],
                      [dict(row, notes="private-sentinel")], '{"case":1,"case":2}'):
            with self.subTest(rows=other):
                self.report(other, valid=False)

    def test_persistent_cohorts_isolate_and_preserve_records(self):
        row = dict(case=1, outcome="first", evidence=[1, 1], uncached_input=200, chief_usage_events=2)
        self.assertEqual(0, self.report(None, "--summary", *self.COHORT)["tasks"])
        self.assertFalse(self.store.exists())
        self.assertEqual({"status": "recorded"}, self.report(row, "--record", *self.COHORT))
        original, = self.store.glob("*.json")
        self.assertEqual(0o700, self.store.stat().st_mode & 0o777)
        self.assertEqual(0o600, original.stat().st_mode & 0o777)
        data = original.read_bytes()
        self.assertEqual({"status": "unchanged"}, self.report(row, "--record", *self.COHORT))
        self.report(dict(row, uncached_input=300), "--record", *self.COHORT, valid=False)
        self.assertEqual(data, original.read_bytes())
        other = ("research", "S3", "0.12.0", "mixed")
        self.report(dict(case=1, outcome="pending", uncached_input=0), "--record", *other)
        summary = self.report("ignored stdin", "--summary", *self.COHORT)
        self.assertEqual(self.report([row]), summary)
        self.assertEqual(0, self.report(None, "--summary", *other)["accepted"])
        pending = self.report(None, "--summary", *other)
        self.assertEqual({"observed": 1, "median": 0}, pending["usage"]["uncached_input"])
        self.assertEqual(1, pending["usage"]["pending_uncached_input_observed"])
        self.assertEqual({"observed": 0, "median": None}, pending["uncached_input"])
        groups = self.report(None, "--summary")["cohorts"]
        self.assertEqual({self.COHORT, other}, {tuple(row["group"]) for row in groups})
        self.assertNotIn('"case"', json.dumps(groups))
        self.assertEqual([0, 1], sorted(row["accepted"] for row in groups))

    def test_follow_up_preserves_finalized_observations_and_original_replay(self):
        row = dict(case=1, outcome="later", days=1)
        self.report(row, "--record", *self.COHORT)
        self.report(dict(case=2, outcome="rejected"), "--record", *self.COHORT)
        for payload in (dict(case=2, days=7, recurred=False), dict(case=3, days=7, recurred=False),
                        dict(case=1, days=2, recurred=None), dict(case=1, days=0, recurred=False),
                        dict(case=1, days=True, recurred=False),
                        dict(case=1, days=6, recurred=False, notes="private-sentinel")):
            self.report(payload, "--follow-up", *self.COHORT, valid=False)
        early = dict(case=1, days=6, recurred=True)
        self.assertEqual({"status": "updated"}, self.report(early, "--follow-up", *self.COHORT))
        self.assertEqual(0, self.report(None, "--summary", *self.COHORT)["recurrence_7d"]["eligible"])
        self.report(dict(early, days=7, recurred=False), "--follow-up", *self.COHORT, valid=False)
        final = dict(early, days=7)
        self.assertEqual({"status": "updated"}, self.report(final, "--follow-up", *self.COHORT))
        self.assertEqual({"status": "unchanged"}, self.report(final, "--follow-up", *self.COHORT))
        self.report(early, "--follow-up", *self.COHORT, valid=False)
        self.assertEqual({"status": "unchanged"}, self.report(row, "--record", *self.COHORT))
        stable = dict(case=4, outcome="first", days=7, recurred=False)
        self.report(stable, "--record", *self.COHORT)
        self.report(dict(case=4, days=8, recurred=True), "--follow-up", *self.COHORT, valid=False)
        self.assertEqual(0.5, self.report(None, "--summary", *self.COHORT)["recurrence_7d"]["rate"])

    def test_private_store_rejects_unsafe_paths_and_invalid_inputs(self):
        row = dict(case=1, outcome="first")
        for cohort in (("private-sentinel", *self.COHORT[1:]), ("code-edit", "S0", *self.COHORT[2:]),
                       (*self.COHORT[:2], "../private-sentinel", "mixed"),
                       (*self.COHORT[:3], "private-sentinel")):
            self.report(row, "--record", *cohort, valid=False)
        self.report(dict(row, notes="private-sentinel"), "--record", *self.COHORT, valid=False)
        self.report('{"case":1,"case":2,"outcome":"first"}', "--record", *self.COHORT, valid=False)
        self.assertFalse(self.store.exists())
        outside = self.home / "private-sentinel"
        outside.mkdir(mode=0o700)
        self.store.symlink_to(outside, target_is_directory=True)
        self.report(row, "--record", *self.COHORT, valid=False)
        self.assertEqual([], list(outside.iterdir()))
        self.store.unlink()
        self.store.mkdir(mode=0o700)
        self.store.chmod(0o755)  # Exercise an unsafe fixture even under umask 077.
        self.report(row, "--record", *self.COHORT, valid=False)
        self.store.chmod(0o700)
        self.report(row, "--record", *self.COHORT)
        store_file, = self.store.glob("*.json")
        original = store_file.read_bytes()
        target = outside / "data"
        target.write_bytes(original)
        target.chmod(0o600)
        store_file.unlink()
        for link in (store_file.symlink_to, lambda source: os.link(source, store_file)):
            link(target)
            self.report(dict(row, case=2), "--record", *self.COHORT, valid=False)
            self.assertEqual(original, target.read_bytes())
            store_file.unlink()
        store_file.write_text('{"private-sentinel":true}')
        store_file.chmod(0o600)
        self.report(dict(row, case=2), "--record", *self.COHORT, valid=False)
        self.assertEqual('{"private-sentinel":true}', store_file.read_text())

    def test_concurrent_recorders_commit_each_case_once(self):
        from concurrent.futures import ThreadPoolExecutor

        rows = [dict(case=case, outcome="first") for case in (1, 1, 2, 3, 4, 5, 6, 7)]
        with ThreadPoolExecutor(max_workers=len(rows)) as workers:
            results = list(workers.map(lambda row: self.report(row, "--record", *self.COHORT), rows))
        self.assertEqual(1, results.count({"status": "unchanged"}))
        self.assertEqual(7, self.report(None, "--summary", *self.COHORT)["tasks"])


class MarkdownSourceChecks(unittest.TestCase):
    def scan(self, source):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "private-sentinel.md"
            path.write_bytes(source)
            result = subprocess.run(
                [sys.executable, str(RESOLVER.with_name("check-markdown-source.py")), str(path)],
                capture_output=True, text=True,
            )
            self.assertNotIn("private-sentinel", result.stdout + result.stderr)
            self.assertEqual("", result.stderr)
            return result.returncode, json.loads(result.stdout)

    def test_flags_controls_and_reencoded_space_without_claiming_a_render(self):
        source = "One line\r\nTemperature $\tau$.\nprivate-sentinel \u200b\b &amp;#x20; &#32;\n"
        status, result = self.scan(source.encode())
        self.assertEqual(1, status)
        self.assertEqual("unverified", result["render_status"])
        self.assertEqual({
            "tab": {"count": 1, "lines": [2]},
            "control_character": {"count": 1, "lines": [3]},
            "format_character": {"count": 1, "lines": [3]},
            "space_entity": {"count": 2, "lines": [3]},
        }, result["findings"])

    def test_clean_utf8_and_invalid_input_have_distinct_status(self):
        self.assertEqual((0, {"render_status": "unverified", "status": "clean", "findings": {}}),
                         self.scan("温度 $\\tau$\r\n".encode()))
        self.assertEqual((2, {"render_status": "unverified", "status": "unavailable",
                              "reason": "invalid_utf8"}), self.scan(bytes([255])))


if __name__ == "__main__":
    unittest.main()
