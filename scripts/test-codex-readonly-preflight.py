#!/usr/bin/env python3
"""Run the production preflight against isolated SQLite fixtures."""

from contextlib import closing
import json
import os
from pathlib import Path
import sqlite3
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

HELPER = Path(os.environ.get(
    "READONLY_PREFLIGHT_HELPER",
    Path(__file__).resolve().parents[1]
    / ".agents/skills/cost-efficient-orchestration/scripts/codex-readonly-preflight.py",
))
CURRENT = "11111111-1111-1111-1111-111111111111"
OTHER = "22222222-2222-2222-2222-222222222222"
MANAGED = {
    "type": "managed",
    "file_system": {
        "type": "restricted",
        "entries": [
            {"path": {"type": "special", "value": {"kind": "root"}}, "access": "read"},
            {"path": {"type": "path", "path": "/private-fixture-account/source"}, "access": "read"},
        ],
    },
    "network": "restricted",
}
READONLY = json.dumps(MANAGED)


def file_snapshot(path):
    info = path.stat()
    return path.read_bytes(), stat.S_IMODE(info.st_mode), info.st_mtime_ns, info.st_ctime_ns


def checkpoint_at_connect(root):
    connect = sqlite3.connect
    database = Path(root) / "state_2.sqlite"
    wal = database.with_name(database.name + "-wal")

    def connect_after_checkpoint(*args, **kwargs):
        # Use a different process so its SQLite locks conflict with POSIX locks
        # held by the preflight. Capture the WAL after the checkpoint attempt.
        checkpoint = (
            "import json, sqlite3, sys;"
            "db = sqlite3.connect(sys.argv[1], timeout=0);"
            "print(json.dumps(db.execute('PRAGMA wal_checkpoint(TRUNCATE)').fetchone()))"
        )
        result = subprocess.check_output([sys.executable, "-B", "-c", checkpoint, str(database)], text=True)
        content, mode, mtime, ctime = file_snapshot(wal)
        (Path(root) / "checkpoint.json").write_text(json.dumps({
            "result": json.loads(result), "content": content.hex(),
            "mode": mode, "mtime": mtime, "ctime": ctime,
        }))
        return connect(*args, **kwargs)

    return patch.object(sqlite3, "connect", connect_after_checkpoint)


class ReadOnlyPreflightTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="preflight-fixture-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def database(self, raw=READONLY, approval="never", generation="2", thread=CURRENT):
        path = self.root / f"state_{generation}.sqlite"
        with closing(sqlite3.connect(path)) as connection, connection:
            connection.execute("CREATE TABLE threads (id TEXT, sandbox_policy TEXT, approval_mode TEXT)")
            connection.execute("INSERT INTO threads VALUES (?, ?, ?)", (thread, raw, approval))
        return path

    def preflight(self, status, *args, thread=CURRENT, concurrent_checkpoint=False):
        # Inject the fixture before metadata lookup. The subprocess never
        # changes HOME/CODEX_HOME or queries the caller's actual state.
        driver = (
            "import runpy, sys; from contextlib import nullcontext;\n"
            "main = runpy.run_path(sys.argv[1])['main'];\n"
            "guard = runpy.run_path(sys.argv[4])['checkpoint_at_connect'](sys.argv[2]) if sys.argv[4] else nullcontext();\n"
            "with guard: sys.exit(main(sys.argv[5:], {'CODEX_HOME': sys.argv[2], 'CODEX_THREAD_ID': sys.argv[3]}))"
        )
        result = subprocess.run(
            [sys.executable, "-B", "-c", driver, str(HELPER), str(self.root), thread,
             str(Path(__file__).resolve()) if concurrent_checkpoint else "", *args],
            capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(result.stderr, "")
        self.assertEqual(result.returncode, status)
        for value in (str(self.root), CURRENT, OTHER, "private-fixture-account"):
            self.assertNotIn(value, result.stdout)
        output = json.loads(result.stdout)
        if status != 2:
            self.assertEqual(set(output), {"status", "filesystem", "reason", "approval", "approval_check"})
            self.assertEqual(output["status"], "pass" if status == 0 else "blocked")
        return output

    def test_observed_managed_shape_and_invoking_thread_only(self):
        path = self.database()
        with closing(sqlite3.connect(path)) as connection, connection:
            connection.execute("INSERT INTO threads VALUES (?, ?, ?)", (OTHER, '{"type":"disabled"}', "on-request"))
        self.assertEqual(self.preflight(0), {
            "status": "pass", "filesystem": "read-only", "reason": "managed-read-only",
            "approval": "never", "approval_check": "not-requested",
        })
        self.assertEqual(self.preflight(1, thread=OTHER)["filesystem"], "not-read-only")

    def test_writable_and_disabled_policies(self):
        for policy in (
            {"type": "workspace-write"},
            {"type": "danger-full-access"},
            {"type": "disabled"},
            dict(MANAGED, file_system={"type": "unrestricted"}),
            dict(MANAGED, file_system={"type": "restricted", "entries": [
                *MANAGED["file_system"]["entries"],
                {"path": {"type": "special", "value": {"kind": "tmpdir"}}, "access": "write"},
            ]}),
        ):
            with self.subTest(policy=policy):
                path = self.database(json.dumps(policy))
                self.assertEqual(self.preflight(1)["filesystem"], "not-read-only")
                path.unlink()

    def test_legacy_read_only(self):
        for policy in (
            {"type": "read-only"},
            {"type": "read-only", "network_access": True},
            {"type": "read-only", "access": {"type": "full-access"}},
            {"type": "read-only", "access": {
                "type": "restricted", "readable_roots": ["/fixture"], "include_platform_defaults": False,
            }},
        ):
            with self.subTest(policy=policy):
                path = self.database(json.dumps(policy))
                self.assertEqual(self.preflight(0)["reason"], "legacy-read-only")
                path.unlink()

    def test_missing_malformed_ambiguous_or_unsupported_policy(self):
        for raw, reason in (
            (None, "policy-missing"),
            ("{private-fixture-account", "policy-malformed"),
            ("[]", "policy-malformed"),
            (b"{}", "policy-malformed"),
            ('{"type":"workspace-write","type":"read-only"}', "policy-malformed"),
            ('{"type":"external-sandbox"}', "policy-unsupported"),
            ('{"type":"read-only","writable_roots":[]}', "policy-unsupported"),
            ('{"type":"read-only","network_access":"false"}', "policy-unsupported"),
            ('{"type":"managed","network":"restricted"}', "policy-unsupported"),
            (json.dumps(dict(MANAGED, file_system={"type": "restricted", "entries": []})), "policy-unsupported"),
            (json.dumps(dict(MANAGED, file_system={"type": "restricted", "entries": [
                {"path": {"type": "path", "path": "/fixture"}, "access": "future-grant"},
            ]})), "policy-unsupported"),
            (json.dumps(dict(MANAGED, file_system={"type": "restricted", "entries": [
                {"path": {"type": "path", "path": "relative-fixture"}, "access": "read"},
            ]})), "policy-unsupported"),
        ):
            with self.subTest(reason=reason, raw=raw):
                path = self.database(raw)
                self.assertEqual(self.preflight(1)["reason"], reason)
                path.unlink()

    def test_highest_numeric_generation_never_falls_back(self):
        self.database()
        self.database('{"type":"workspace-write"}', generation="10")
        self.database(generation="99-backup")
        latest = self.root / "state_10.sqlite"
        self.assertEqual(self.preflight(1)["filesystem"], "not-read-only")
        with closing(sqlite3.connect(latest)) as connection, connection:
            connection.execute("DELETE FROM threads")
        self.assertEqual(self.preflight(1)["reason"], "thread-metadata-unavailable")
        latest.write_text("invalid database private-fixture-account")
        self.assertEqual(self.preflight(1)["reason"], "state-unavailable")

    def test_highest_generation_directory_or_symlink_blocks_older_database(self):
        older = self.database()
        self.preflight(0)
        newest = self.root / "state_10.sqlite"
        newest.mkdir()
        with self.subTest(kind="directory"):
            self.assertEqual(self.preflight(1)["reason"], "state-unavailable")
        newest.rmdir()
        newest.symlink_to(older.name)
        with self.subTest(kind="symlink"):
            self.assertEqual(self.preflight(1)["reason"], "state-unavailable")

    def test_invalid_unicode_inside_read_paths_blocks_with_sanitized_receipt(self):
        for suffix in ("\ud800", "\udfff"):
            path_text = "/private-fixture-account/" + suffix
            for policy in (
                dict(MANAGED, file_system={"type": "restricted", "entries": [
                    {"path": {"type": "path", "path": path_text}, "access": "read"},
                ]}),
                {"type": "read-only", "access": {"type": "restricted", "readable_roots": [path_text]}},
            ):
                with self.subTest(policy=policy["type"], suffix=ascii(suffix)):
                    path = self.database(json.dumps(policy))
                    try:
                        output = self.preflight(1)
                        self.assertEqual(output["filesystem"], "unknown")
                        self.assertEqual(output["reason"], "policy-unsupported")
                    finally:
                        path.unlink()
        valid = {"type": "read-only", "access": {"type": "restricted", "readable_roots": ["/fixture/\U0001f680"]}}
        self.database(json.dumps(valid))
        self.preflight(0)

    def test_missing_and_ambiguous_thread_metadata(self):
        self.assertEqual(self.preflight(1)["reason"], "thread-metadata-unavailable")
        self.assertEqual(self.preflight(1, thread="private-fixture-account")["reason"], "thread-id-unavailable")
        path = self.database()
        with closing(sqlite3.connect(path)) as connection, connection:
            connection.execute("INSERT INTO threads SELECT * FROM threads")
        self.assertEqual(self.preflight(1)["reason"], "thread-metadata-unavailable")
        with closing(sqlite3.connect(path)) as connection, connection:
            connection.execute("ALTER TABLE threads RENAME COLUMN sandbox_policy TO unrelated")
        self.assertEqual(self.preflight(1)["reason"], "state-unavailable")

    def test_optional_approval_and_privacy(self):
        for approval, expected in (("never", "match"), ('"never"', "match"), ("on-request", "mismatch"),
                                   (None, "unknown"), ("private-fixture-account", "unknown")):
            with self.subTest(expected=expected):
                path = self.database(approval=approval)
                self.assertEqual(self.preflight(0)["approval_check"], "not-requested")
                status = 0 if expected == "match" else 1
                self.assertEqual(self.preflight(status, "--expect-approval", "never")["approval_check"], expected)
                path.unlink()
        path = self.database()
        with closing(sqlite3.connect(path)) as connection, connection:
            connection.execute("ALTER TABLE threads RENAME COLUMN approval_mode TO unrelated")
        self.assertEqual(self.preflight(0)["approval"], "unknown")
        self.assertEqual(self.preflight(1, "--expect-approval", "never")["approval_check"], "unknown")
        self.assertEqual(self.preflight(2, "--expect-approval", "private-fixture-account"), {
            "status": "blocked", "reason": "invalid-arguments",
        })

    def snapshot(self):
        return {path.name: file_snapshot(path) for path in self.root.iterdir()}

    def test_nonmutation_in_rollback_mode(self):
        self.database()
        before = self.snapshot()
        self.preflight(0, "--expect-approval", "never")
        self.assertTrue(before == self.snapshot(), "permission check modified rollback-mode fixture")

    def test_live_wal_evidence_and_nonmutation(self):
        path = self.database()
        with closing(sqlite3.connect(path)) as writer:
            self.assertEqual(writer.execute("PRAGMA journal_mode=WAL").fetchone()[0], "wal")
            with writer:
                writer.execute("UPDATE threads SET sandbox_policy = ?", ('{"type":"workspace-write"}',))
            before = self.snapshot()
            expected = "unknown" if os.geteuid() == 0 else "not-read-only"
            self.assertEqual(self.preflight(1)["filesystem"], expected)
            self.assertTrue(before == self.snapshot(), "permission check modified live WAL fixture")
        before = self.snapshot()
        self.assertEqual(self.preflight(1)["reason"], "state-unavailable")
        self.assertTrue(before == self.snapshot(), "permission check created a missing WAL sidecar")

    def test_empty_wal_or_shm_with_distinct_mode_is_never_modified(self):
        path = self.database()
        path.chmod(0o640)
        wal = path.with_name(path.name + "-wal")
        shm = path.with_name(path.name + "-shm")
        with closing(sqlite3.connect(path)) as writer:
            self.assertEqual(writer.execute("PRAGMA journal_mode=WAL").fetchone()[0], "wal")
            with writer:
                writer.execute("UPDATE threads SET approval_mode = ?", ('"never"',))
            live_wal = wal.read_bytes()
            live_shm = shm.read_bytes()
        for empty in (wal, shm):
            with self.subTest(sidecar=empty.suffix):
                wal.write_bytes(b"" if empty == wal else live_wal)
                shm.write_bytes(b"" if empty == shm else live_shm)
                empty.chmod(0o600)
                before = self.snapshot()
                try:
                    self.assertEqual(self.preflight(1)["reason"], "state-unavailable")
                finally:
                    self.assertTrue(before == self.snapshot(), "permission check modified fixture bytes or metadata")

    def test_checkpoint_cannot_truncate_inspected_wal_before_sqlite_connect(self):
        database = self.database()
        database.chmod(0o640)
        wal = database.with_name(database.name + "-wal")
        checkpoint_result = self.root / "checkpoint.json"
        with closing(sqlite3.connect(database)) as writer:
            self.assertEqual(writer.execute("PRAGMA journal_mode=WAL").fetchone()[0], "wal")
            with writer:
                writer.execute("UPDATE threads SET approval_mode = ?", ('"never"',))
            wal.chmod(0o600)
            before = file_snapshot(wal)
            self.assertTrue(before[0])
            if os.geteuid() == 0:
                self.assertEqual(self.preflight(1, concurrent_checkpoint=True)["reason"], "state-unavailable")
                self.assertFalse(checkpoint_result.exists())
                self.assertTrue(before == file_snapshot(wal), "root preflight changed the WAL")
                return
            output = self.preflight(0, "--expect-approval", "never", concurrent_checkpoint=True)
            self.assertEqual(output["approval_check"], "match")
            observed = json.loads(checkpoint_result.read_text())
            after_checkpoint = (bytes.fromhex(observed["content"]), observed["mode"],
                                observed["mtime"], observed["ctime"])
            after_preflight = file_snapshot(wal)
            for field, checkpoint_value, preflight_value in zip(
                ("bytes", "mode", "mtime", "ctime"), after_checkpoint, after_preflight
            ):
                with self.subTest(field=field):
                    self.assertTrue(checkpoint_value == preflight_value,
                                    f"preflight changed WAL {field} after the checkpoint attempt")
            with self.subTest(invariant="checkpoint blocked through SQLite open"):
                self.assertEqual(observed["result"][0], 1, "TRUNCATE checkpoint was allowed")
                self.assertTrue(before == after_checkpoint, "blocked checkpoint changed the WAL")


if __name__ == "__main__":
    unittest.main()
