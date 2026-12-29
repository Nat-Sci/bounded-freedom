#!/usr/bin/env python3
"""Plan or explicitly launch one fresh, read-only Codex worker. Never retry."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
READ_ONLY = ("Scout", "Reviewer")
METRICS = ("input_tokens", "cached_input_tokens", "output_tokens", "reasoning_output_tokens")
PAIR = r"gpt-[0-9.]+-[a-z]+/(?:low|medium|high|xhigh|max|ultra|persistent)"


def thread():
    return os.getenv("CODEX_THREAD_ID") or os.getenv("CODEX_SESSION_ID")


def tag(value):
    return hashlib.sha256(value.encode()).hexdigest()


def check(pair):
    """Runs inside the worker. The parent checks the thread binding on return."""
    if not thread() or not re.fullmatch(PAIR, pair):
        raise ValueError
    policy = subprocess.run([sys.executable, HERE / "codex-readonly-preflight.py",
                             "--expect-approval", "never"], capture_output=True)
    if policy.returncode or json.loads(policy.stdout)["status"] != "pass":
        return {"status": "blocked", "reason": "permissions"}
    actual = subprocess.run(["sh", HERE / "codex-runtime-metadata.sh", "--expect-pair", pair],
                            capture_output=True)
    info = json.loads(actual.stdout)
    if actual.returncode or info.get("pair_check") != "match":
        return {"status": "blocked", "reason": "identity"}
    return {"status": "verified", "binding": tag(thread()), "pair": pair,
            "policy_freshness": info["policy_freshness"]}


def usage(raw):
    if not isinstance(raw, dict):
        raw = {}
    data = {k: n if type(n := raw.get(k)) is int and n >= 0 else None for k in METRICS}
    inp, cached, out, reasoning = data.values()
    if inp is not None and cached is not None and cached > inp:
        data["cached_input_tokens"] = None
    if out is not None and reasoning is not None and reasoning > out:
        data["reasoning_output_tokens"] = None
    data["total_tokens"] = inp + out if inp is not None and out is not None else None
    return data


def private_dir(create=False):
    root = Path.home() / ".bounded-freedom"
    if create:
        root.mkdir(mode=0o700, exist_ok=True)
    info = root.lstat()
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
        raise ValueError
    return root


def save(parent, child, row):
    if not parent or not child or child == parent:
        return False
    try:
        name = f"worker-{tag(parent)}-{tag(child)}.json"
        fd = os.open(private_dir(True) / name, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w") as f:
            json.dump(row, f)
        return True
    except (OSError, ValueError):
        return False


def cli_turns(parent, start, end, native):
    """Only wrapper-launched, non-native children of this Chief and time window."""
    try:
        root = private_dir()
    except FileNotFoundError:
        return
    skip = {tag(value) for value in native if value}
    prefix = f"worker-{tag(parent)}-"
    for path in root.glob(prefix + "*.json"):
        key = path.stem[len(prefix):]
        if key in skip or not re.fullmatch("[0-9a-f]{64}", key):
            continue
        info = path.lstat()
        if (not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid() or
                info.st_mode & 0o077 or info.st_nlink != 1 or info.st_size > 2048):
            raise ValueError
        row = json.loads(path.read_bytes())
        if not start <= row["start_ms"] <= row["complete_ms"] <= end:
            continue
        if row["role"] not in READ_ONLY or not re.fullmatch(PAIR + "|unknown/unknown", row["pair"]):
            raise ValueError
        data = usage(row["usage"])
        inp, cached = data["input_tokens"], data["cached_input_tokens"]
        model, effort = row["pair"].split("/")
        yield dict(worker_id=key, role=row["role"], model=model, reasoning_effort=effort,
                   start_ms=row["start_ms"], complete_ms=row["complete_ms"] - row["start_ms"], added=data,
                   uncached_input_tokens=inp-cached if None not in (inp, cached) else None)


def launch(plan, risk, brief):
    role, model, effort = plan["role"], plan["model"], plan["effort"]
    pair = f"{model}/{effort}"
    if (role not in READ_ONLY or not re.fullmatch(PAIR, pair) or not brief.strip()
            or len(brief) > 16384 or b"\0" in brief or not risk):
        raise ValueError
    if (risk in ("S3", "S4") and plan["task"] == "routine-review"):
        raise ValueError
    # Keep the command separate from prose. Task material is data, never shell syntax.
    prompt = f"""You are the sole {role} worker, {risk}, {plan['task']}/{plan['subtype']}, {pair}.
The Chief retains decisions. Read only, no delegation, network, approvals, changes or retries.
Run only this exact command first. Stop on anything except verified.
python3 "$HOME/.agents/skills/cost-efficient-orchestration/scripts/codex-worker.py" --check {pair}

Only after that gate, inspect the scoped evidence. Return one concise finding with checks,
gaps and relative evidence, without local identities, paths or raw logs. The launcher collects usage.
""".encode() + brief
    command = ["codex", "exec", "--json", "--sandbox", "read-only", "-c", 'approval_policy="never"',
               "--model", model, "-c", f'model_reasoning_effort="{effort}"', "-"]
    started = time.time_ns() // 1_000_000
    proc = subprocess.run(command, input=prompt, capture_output=True)
    events, malformed = [], False
    for line in proc.stdout.splitlines():
        try:
            event = json.loads(line)
            if not isinstance(event, dict) or not isinstance(event.get("type"), str):
                raise ValueError
            events.append(event)
        except ValueError:
            malformed = True
    starts = [e.get("thread_id") for e in events if e["type"] == "thread.started"]
    child = starts[0] if len(starts) == 1 and isinstance(starts[0], str) else None
    turns = [e for e in events if e["type"] == "turn.completed"]
    single = len(turns) == 1 and sum(e["type"] == "turn.started" for e in events) == 1
    metrics = usage(turns[0].get("usage") if single else None)
    items = [e["item"] for e in events if e["type"] == "item.completed" and isinstance(e.get("item"), dict)]
    actions = [i for i in items if i.get("type") not in ("reasoning", "agent_message", "todo_list")]
    first = actions[0] if actions else {}
    gate = {}
    if first.get("type") == "command_execution":
        try:
            gate = json.loads(first.get("aggregated_output", ""))
        except (TypeError, ValueError):
            pass
    verified = bool(child and child != thread() and first.get("exit_code") == 0
                    and isinstance(gate, dict) and gate.get("status") == "verified"
                    and gate.get("pair") == pair and gate.get("binding") == tag(child))
    messages = [i["text"] for i in items[items.index(first)+1:] if i.get("type") == "agent_message"
                and isinstance(i.get("text"), str)] if verified else []
    answer = messages[-1].split("TASK RESOURCE SNAPSHOT")[0].strip() if messages else ""
    private = str(Path.home()) in answer or re.search(r"\b[\da-fA-F]{8}(?:-[\da-fA-F]{4}){3}-[\da-fA-F]{12}\b", answer)
    ready = (verified and single and not malformed and proc.returncode == 0 and answer and not private and
             not any(e["type"] in ("turn.failed", "error") for e in events))
    record = dict(role=role, pair=pair if verified else "unknown/unknown", usage=metrics,
                  start_ms=started, complete_ms=time.time_ns() // 1_000_000)
    saved = save(thread(), child, record)
    receipt = dict(status="returned" if ready else "blocked", role=role, planned=pair, actual=record["pair"],
                   launched=True if child and child != thread() else None, usage=metrics, recorded=saved,
                   fallback=plan["fallback"], policy_freshness=gate.get("policy_freshness") if verified else None)
    if ready:
        receipt.update(result=answer[:2400], truncated=len(answer) > 2400)
    else:
        reason = gate.get("reason") if isinstance(gate, dict) else None
        receipt["reason"] = (reason if reason in ("identity", "permissions") else
                             "startup_unverified" if not verified else "incomplete_return")
    return receipt


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError


def main(args):
    if len(args) == 2 and args[0] == "--check":
        return check(args[1])
    if (HERE.parent / "PAUSED.md").exists() and args not in (["--help"], ["-h"]):
        return {"status": "blocked", "reason": "model_selection_paused"}
    parser = Parser(allow_abbrev=False)
    parser.add_argument("task")
    parser.add_argument("--subtype", default="default")
    parser.add_argument("--risk", choices=("S0", "S1", "S2", "S3", "S4"))
    parser.add_argument("--run", action="store_true", help="Launch one read-only worker with ticket on stdin")
    parser.add_argument("--depth-approved", action="store_true")
    parser.add_argument("--exclude", nargs="*", default=[])
    opt = parser.parse_args(args)
    catalog = subprocess.run(["codex", "debug", "models"], capture_output=True, check=True)
    command = [sys.executable, HERE / "resolve-model-route.py", opt.task, "--subtype", opt.subtype,
               "--surface", "cli", "--cli-catalog", "-", "--exclude", *opt.exclude]
    if opt.depth_approved:
        command.append("--depth-approved")
    plan = json.loads(subprocess.run(command, input=catalog.stdout, capture_output=True).stdout)
    if not opt.run or plan["status"] != "selected":
        return plan
    return launch(plan, opt.risk, sys.stdin.buffer.read(16385))


if __name__ == "__main__":
    try:
        result = main(sys.argv[1:])
    except (ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError):
        result = {"status": "blocked", "reason": "invalid_request_or_unavailable"}
    print(json.dumps(result, ensure_ascii=False))
    sys.exit(0 if result["status"] in ("selected", "verified", "returned") else 1)
