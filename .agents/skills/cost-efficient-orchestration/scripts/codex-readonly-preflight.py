#!/usr/bin/env python3
"""Check the invoking Codex thread's persisted filesystem permission metadata."""

import argparse
from contextlib import ExitStack, closing
import json
import os
from pathlib import Path
import re
import sqlite3
import stat

try:
    import fcntl
except ImportError:
    fcntl = None


# SQLite's Unix VFS uses these byte offsets in the WAL-index (-shm) file.
WAL_WRITE_LOCK = 120
WAL_WRITE_AND_CHECKPOINT_LOCK_BYTES = 2
WAL_SHM_INIT_LOCK = 128


def newest_database(root):
    candidates = []
    for path in root.iterdir():
        generation = re.fullmatch(r"state_([0-9]+)\.sqlite", path.name)
        if generation:
            candidates.append((int(generation[1]), path.name, path))
    if not candidates:
        return None
    path = max(candidates)[2]
    if not stat.S_ISREG(path.lstat().st_mode):
        raise OSError
    return path


def present_sidecar(path, suffix):
    try:
        info = path.with_name(path.name + suffix).lstat()
    except FileNotFoundError:
        return False
    # Unix SQLite can change the mode of an empty sidecar during open.
    if not stat.S_ISREG(info.st_mode) or info.st_size == 0:
        raise OSError
    return True


def read_thread(path, thread_id):
    if fcntl is None:
        raise OSError
    path = path.absolute()
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as database, ExitStack() as locks:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise OSError
        # The main DB lock excludes journal-mode changes and last-close WAL
        # cleanup. A TRUNCATE checkpoint uses separate WAL-index locks.
        fcntl.lockf(database, fcntl.LOCK_SH | fcntl.LOCK_NB, 510, 0x40000002)
        header = database.read(20)
        versions = header[18:20]
        if not header.startswith(b"SQLite format 3\0") or versions not in (b"\x01\x01", b"\x02\x02"):
            raise ValueError
        present_sidecar(path, "-journal")
        if versions == b"\x02\x02":
            # Unix SQLite can create a missing WAL even with mode=ro, and as
            # root can change SHM ownership.
            if os.geteuid() == 0 or not present_sidecar(path, "-shm"):
                raise OSError
            shm_path = path.with_name(path.name + "-shm")
            shm_fd = os.open(shm_path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
            locks.callback(os.close, shm_fd)
            fcntl.lockf(shm_fd, fcntl.LOCK_SH | fcntl.LOCK_NB, 1, WAL_SHM_INIT_LOCK)
            fcntl.lockf(shm_fd, fcntl.LOCK_SH | fcntl.LOCK_NB,
                        WAL_WRITE_AND_CHECKPOINT_LOCK_BYTES, WAL_WRITE_LOCK)
            # Validate after acquiring the locks and retain them until SQLite has
            # opened and read the WAL. A checkpoint cannot empty it in this gap.
            shm = os.fstat(shm_fd)
            if not stat.S_ISREG(shm.st_mode) or not shm.st_size:
                raise OSError
            if not present_sidecar(path, "-wal"):
                raise OSError
        elif present_sidecar(path, "-wal") or present_sidecar(path, "-shm"):
            raise OSError
        uri = path.as_uri() + "?mode=ro&vfs=unix&readonly_shm=1"
        with closing(sqlite3.connect(uri, uri=True, timeout=0.25)) as connection:
            columns = {row[1] for row in connection.execute("PRAGMA table_info(threads)")}
            approval_column = "approval_mode" if "approval_mode" in columns else "NULL"
            return connection.execute(
                f"SELECT sandbox_policy, {approval_column} FROM threads WHERE id = ? LIMIT 2",
                (thread_id,),
            ).fetchall()


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError
    return result


def absolute_path(path):
    return (
        isinstance(path, str)
        and path.startswith("/")
        and "\0" not in path
        and not any("\ud800" <= char <= "\udfff" for char in path)
    )


def valid_path(descriptor):
    if not isinstance(descriptor, dict):
        return False
    if set(descriptor) == {"type", "path"} and descriptor["type"] == "path":
        return absolute_path(descriptor["path"])
    if set(descriptor) == {"type", "value"} and descriptor["type"] == "special":
        value = descriptor["value"]
        return (
            isinstance(value, dict)
            and set(value) == {"kind"}
            and value["kind"] in ("root", "minimal", "project_roots", "current_working_directory", "tmpdir", "slash_tmp")
        )
    return False


def legacy_read_only(policy):
    if set(policy) - {"type", "network_access", "access"} or not isinstance(policy.get("network_access", False), bool):
        return False
    access = policy.get("access", {"type": "full-access"})
    if access == {"type": "full-access"}:
        return True
    if not isinstance(access, dict) or set(access) - {"type", "include_platform_defaults", "readable_roots"}:
        return False
    roots = access.get("readable_roots", [])
    return (
        access.get("type") == "restricted"
        and isinstance(access.get("include_platform_defaults", True), bool)
        and isinstance(roots, list)
        and all(absolute_path(root) for root in roots)
    )


def filesystem_policy(raw):
    if raw is None:
        return "unknown", "policy-missing"
    if not isinstance(raw, str):
        return "unknown", "policy-malformed"
    try:
        policy = json.loads(raw, object_pairs_hook=unique_object)
    except (ValueError, RecursionError):
        return "unknown", "policy-malformed"
    if not isinstance(policy, dict) or not isinstance(policy.get("type"), str):
        return "unknown", "policy-malformed"
    kind = policy["type"]
    if kind in ("disabled", "danger-full-access", "workspace-write"):
        return "not-read-only", "policy-writable"
    if kind == "read-only":
        if legacy_read_only(policy):
            return "read-only", "legacy-read-only"
        return "unknown", "policy-unsupported"
    if kind != "managed" or set(policy) != {"type", "file_system", "network"}:
        return "unknown", "policy-unsupported"
    filesystem = policy["file_system"]
    if not isinstance(filesystem, dict) or policy["network"] not in ("restricted", "enabled"):
        return "unknown", "policy-unsupported"
    if filesystem.get("type") == "unrestricted":
        return "not-read-only", "policy-writable"
    if set(filesystem) != {"type", "entries"} or filesystem["type"] != "restricted":
        return "unknown", "policy-unsupported"
    entries = filesystem["entries"]
    if not isinstance(entries, list) or not entries:
        return "unknown", "policy-unsupported"
    for entry in entries:
        if not isinstance(entry, dict) or set(entry) != {"path", "access"} or not valid_path(entry["path"]):
            return "unknown", "policy-unsupported"
        if entry["access"] == "write":
            return "not-read-only", "policy-writable"
        if entry["access"] != "read":
            return "unknown", "policy-unsupported"
    return "read-only", "managed-read-only"


def approval_policy(raw):
    for mode in ("never", "on-request", "on-failure", "untrusted"):
        if raw in (mode, json.dumps(mode)):
            return mode
    return "unknown"


def observe(env):
    thread_id = env.get("CODEX_THREAD_ID") or env.get("CODEX_SESSION_ID")
    if not thread_id or not re.fullmatch(r"[0-9A-Fa-f-]+", thread_id):
        return "unknown", "thread-id-unavailable", "unknown"
    root = env.get("CODEX_HOME")
    if not root and env.get("HOME"):
        root = Path(env["HOME"]) / ".codex"
    if not root:
        return "unknown", "state-root-unavailable", "unknown"
    try:
        path = newest_database(Path(root))
        rows = read_thread(path, thread_id) if path is not None else []
    except (OSError, ValueError, sqlite3.Error):
        return "unknown", "state-unavailable", "unknown"
    if len(rows) != 1:
        return "unknown", "thread-metadata-unavailable", "unknown"
    raw_policy, raw_approval = rows[0]
    filesystem, reason = filesystem_policy(raw_policy)
    return filesystem, reason, approval_policy(raw_approval)


class PreflightArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        # argparse's default diagnostic echoes arbitrary caller input.
        print('{"status":"blocked","reason":"invalid-arguments"}')
        raise SystemExit(2)


def main(argv=None, env=None):
    parser = PreflightArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--expect-approval", choices=["never"])
    args = parser.parse_args(argv)
    filesystem, reason, approval = observe(os.environ if env is None else env)
    approval_check = "not-requested"
    if args.expect_approval:
        approval_check = {"never": "match", "unknown": "unknown"}.get(approval, "mismatch")
    passed = filesystem == "read-only" and approval_check in ("match", "not-requested")
    print(json.dumps({
        "status": "pass" if passed else "blocked",
        "filesystem": filesystem,
        "reason": reason,
        "approval": approval,
        "approval_check": approval_check,
    }, separators=(",", ":")))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
