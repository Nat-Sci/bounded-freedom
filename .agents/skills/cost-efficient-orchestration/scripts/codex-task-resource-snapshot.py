#!/usr/bin/env python3
"""Compute compact resource snapshots from Codex state and rollout telemetry."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import runpy
import sqlite3
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple


UTC = dt.timezone.utc
TEXT_PREFIX = "TASK RESOURCE SNAPSHOT"
METADATA_SOURCE = "local-codex-event-telemetry"
COVERAGE = "pre-final-checkpoint"
CHILD_COVERAGE_REASON = "child coverage unavailable"

TOKEN_FIELDS = (
    "input_tokens",
    "cached_input_tokens",
    "output_tokens",
    "reasoning_output_tokens",
    "total_tokens",
)

# Standard comparison, per million uncached input, cached input, output.
# Two separate price cards and their limits are documented in resource-receipt.md.
RATE_DATE = "2026-12-17"
RATES = {  # Codex credits, API short-context USD
    "gpt-6.3-astra": ((200, 10, 1000), (8, .40, 40)),
    "gpt-6.2-astra": ((200, 10, 1000), (8, .40, 40)),
    "gpt-6.2-sol": ((50, 2.5, 250), (2, .10, 10)),
    "gpt-6.1-sol": ((50, 2.5, 250), (2, .10, 10)),
    "gpt-6.1-terra": ((25, 1.25, 125), (1, .05, 5)),
    "gpt-6-astra": ((250, 25, 1250), (10, 1, 50)),
    "gpt-6-sol": ((50, 5, 250), (2, .20, 10)),
    "gpt-6-luna": ((2.5, .25, 12.5), (.10, .01, .50)),
    "gpt-5.6-sol": ((125, 12.5, 750), (5, .50, 30)),
    "gpt-5.6-terra": ((50, 5, 300), (2, .20, 12)),
    "gpt-5.6-luna": ((5, .50, 30), (.20, .02, 1.20)),
}


def price_turn(model, added, uncached):
    quantities = (uncached, added.get("cached_input_tokens"), added.get("output_tokens"))
    if (model not in RATES or not all(type(n) is int and n >= 0 for n in quantities)
            or sum(quantities[:2]) != added.get("input_tokens")):
        return None
    # Integer hundredths per million. Round only the displayed amount.
    return [sum(n * round(rate * 100) for n, rate in zip(quantities, card)) for card in RATES[model]]


def cost_summary(rows, status):
    priced = sum(r.get("priced_turns", 0) for r in rows)
    turns = sum(r["turn_count"] for r in rows)
    coverage = ("unknown" if not priced else "complete" if priced == turns and status == "observed"
                else "partial")
    return dict(rate_date=RATE_DATE, basis="standard", coverage=coverage, priced_turns=priced, turns=turns,
                **{k: round(sum((r.get(k) or 0) for r in rows), 8) if priced else None
                   for k in ("codex_credits", "api_short_usd")})


def price_text(row):
    if row.get("codex_credits") is None:
        return "unknown"
    return f"{row['codex_credits']:.8g} credits | API Short USD {row['api_short_usd']:.8g}"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--format",
        choices=("json", "text"),
        default="json",
        help="Output format.",
    )
    parser.add_argument("--codex-home", dest="codex_home", default=None, help="Codex home directory.")
    parser.add_argument("--thread-id", dest="thread_id", default=None, help="Chief thread identifier.")
    parser.add_argument("--workers", type=nonnegative_int, default=None,
                        help="Independently confirmed number of actual workers this turn.")
    parser.add_argument("--record-turn", nargs=4, metavar=("KIND", "RISK", "VERSION", "ADOPTION"),
                        help="Record one single-turn task from anonymous outcome JSON on stdin.")
    parser.add_argument(
        "--now",
        default=None,
        help="ISO-8601 UTC checkpoint timestamp override for deterministic fixtures.",
    )
    return parser.parse_args()


def nonnegative_int(value: str) -> int:
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError("workers must be nonnegative")
    return number


def parse_utc_timestamp(value: Optional[object]) -> Optional[dt.datetime]:
    if value is None:
        return None
    if isinstance(value, (int, float)):
        number = float(value)
        if number > 10_000_000_000:
            number /= 1000
        return dt.datetime.fromtimestamp(number, UTC)
    if not isinstance(value, str):
        return None
    text = value.strip()
    if not text:
        return None
    if text.endswith("Z"):
        text = f"{text[:-1]}+00:00"
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}", text):
        text = f"{text}+00:00"
    try:
        parsed = dt.datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=UTC)
    return parsed.astimezone(UTC)


def to_epoch_ms(value: dt.datetime) -> int:
    return int(value.timestamp() * 1000)


def format_ms(value: Optional[int]) -> str:
    if value is None:
        return "unknown"
    ms = int(max(0, value))
    secs = ms // 1000
    mins, sec = divmod(secs, 60)
    hours, mins = divmod(mins, 60)
    if hours:
        return f"{hours}h {mins}m {sec}s"
    if mins:
        return f"{mins}m {sec}s"
    return f"{sec}s"


def format_int(value: int) -> str:
    return f"{int(value):,}"


def aggregate_tokens(rows: Sequence[Dict[str, object]]) -> Dict[str, object]:
    result = {
        field: (sum(int(row[field]) for row in rows)
                if rows and all(row.get(field) is not None for row in rows) else None)
        for field in TOKEN_FIELDS
    }
    result["uncached_input_tokens"] = (
        sum(int(row["uncached_input_tokens"]) for row in rows)
        if rows and all(row.get("uncached_input_tokens") is not None for row in rows)
        else None
    )
    return result


def known_token_subtotal(rows: Sequence[Dict[str, object]]) -> Dict[str, object]:
    subtotal = {}
    for field in (*TOKEN_FIELDS, "uncached_input_tokens"):
        values = [int(row["known_tokens"][field]) for row in rows
                  if row["known_tokens"][field] is not None]
        subtotal[field] = sum(values) if values else None
    return subtotal


def format_optional_int(value: object) -> str:
    return "unknown" if value is None else format_int(int(value))


def valid_pair(values: object) -> bool:
    if not isinstance(values, dict):
        return False
    a, b = values.get("input_tokens"), values.get("cached_input_tokens")
    return type(a) is int and type(b) is int and 0 <= b <= a


def add_reason(reasons: List[str], reason: str) -> None:
    if reason and reason not in reasons:
        reasons.append(reason)


def parse_int(value: object) -> Optional[int]:
    if value is None or isinstance(value, bool):
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def resolve_codex_home(args_home: Optional[str]) -> Optional[Path]:
    explicit = args_home if args_home is not None else os.environ.get("CODEX_HOME")
    if explicit and str(explicit).strip():
        return Path(explicit)
    home_env = os.environ.get("HOME")
    if home_env:
        return Path(home_env) / ".codex"
    return None


def latest_state_file(codex_home: Path) -> Optional[Path]:
    if not codex_home.exists():
        return None
    pattern = re.compile(r"^state_(\d+)\.sqlite$")
    latest_num = -1
    latest_path = None
    for entry in codex_home.iterdir():
        if not entry.is_file():
            continue
        match = pattern.match(entry.name)
        if not match:
            continue
        candidate = int(match.group(1))
        if candidate > latest_num:
            latest_num = candidate
            latest_path = entry
    return latest_path


def read_jsonl(path: Path) -> Iterable[Dict[str, object]]:
    with path.open("r", encoding="utf-8") as handle:
        for raw in handle:
            line = raw.strip()
            if not line:
                continue
            try:
                data = json.loads(line)
            except (json.JSONDecodeError, TypeError):
                continue
            if isinstance(data, dict):
                yield data


def load_rollout_owner_and_turns(path: Path) -> Tuple[Optional[str], List[Tuple[str, int]]]:
    owner: Optional[str] = None
    turns_by_id: Dict[str, int] = {}
    for record in read_jsonl(path):
        if record.get("type") != "turn_context":
            if record.get("type") == "session_meta" and owner is None:
                payload = record.get("payload")
                if isinstance(payload, dict):
                    owner_id = payload.get("id")
                    if isinstance(owner_id, str) and owner_id.strip():
                        owner = owner_id
            continue

        payload = record.get("payload")
        if not isinstance(payload, dict):
            continue
        turn_id = payload.get("turn_id")
        if not isinstance(turn_id, str) or not turn_id:
            continue
        start_time = parse_utc_timestamp(record.get("timestamp"))
        if start_time is None:
            continue
        start_ms = to_epoch_ms(start_time)
        prior_start = turns_by_id.get(turn_id)
        if prior_start is None or start_ms < prior_start:
            turns_by_id[turn_id] = start_ms
    return owner, sorted(turns_by_id.items(), key=lambda item: item[1])


def row_to_dict(cursor: sqlite3.Cursor, row: sqlite3.Row) -> Dict[str, object]:
    return {col[0]: row[idx] for idx, col in enumerate(cursor.description or [])}


def fetch_chief_thread(cursor: sqlite3.Cursor, thread_id: str) -> Optional[Dict[str, object]]:
    cursor.execute(
        """
        SELECT id, model, reasoning_effort, agent_role, rollout_path
        FROM threads
        WHERE id = ?
        LIMIT 1
        """,
        (thread_id,),
    )
    row = cursor.fetchone()
    if row is None:
        return None
    return row_to_dict(cursor, row)


def fetch_direct_children(cursor: sqlite3.Cursor, parent_id: str) -> List[Dict[str, object]]:
    cursor.execute(
            """
            SELECT
              edges.child_thread_id AS child_id,
              child.rollout_path,
              child.model,
              child.reasoning_effort,
              child.agent_role
            FROM thread_spawn_edges AS edges
            LEFT JOIN threads AS child
            ON child.id = edges.child_thread_id
            WHERE edges.parent_thread_id = ?
            """,
            (parent_id,),
        )
    rows = cursor.fetchall()

    return [
        {
            "id": row["child_id"],
            "rollout_path": row["rollout_path"],
            "model": row["model"],
            "reasoning_effort": row["reasoning_effort"],
            "agent_role": row["agent_role"],
        }
        for row in rows
    ]


def extract_token_totals(payload: object, key: str) -> Optional[Dict[str, Optional[int]]]:
    if not isinstance(payload, dict):
        return None
    info = payload.get("info")
    if not isinstance(info, dict):
        return None
    values = info.get(key)
    if not isinstance(values, dict):
        return None
    result: Dict[str, Optional[int]] = {}
    for field in TOKEN_FIELDS:
        result[field] = parse_int(values.get(field))
    return result


def parse_turn_id(record: Dict[str, object]) -> Optional[str]:
    payload = record.get("payload")
    if not isinstance(payload, dict):
        return None
    turn_id = payload.get("turn_id")
    if isinstance(turn_id, str) and turn_id:
        return turn_id
    return None


def parse_rollout_turns(
    path: Path,
    thread_id: str,
    model: str,
    effort: str,
    role: str,
    selected_turns: Sequence[str],
    reasons: List[str],
    is_child: bool = False,
) -> List[Dict[str, object]]:
    selected_turns = list(dict.fromkeys(selected_turns))
    states = {
        turn_id: {
            "role": role,
            "model": model,
            "reasoning_effort": effort,
            "start_ms": None,
            "complete_ms": None,
            "added": {field: None for field in TOKEN_FIELDS},
            "missing": set(),
            "uncached": 0,
            "uncached_seen": False,
            "uncached_valid": True,
            "usage_events": 0,
        }
        for turn_id in selected_turns
    }

    owner: Optional[str] = None
    file_totals: Dict[str, Optional[int]] = {field: None for field in TOKEN_FIELDS}
    active_turn: Optional[str] = None
    previous_pair_valid = True

    for record in read_jsonl(path):
        record_type = record.get("type")
        if record_type == "session_meta":
            if owner is None and isinstance(record.get("payload"), dict):
                payload = record["payload"]
                if isinstance(payload, dict):
                    payload_id = payload.get("id")
                    if isinstance(payload_id, str) and payload_id:
                        owner = payload_id
            continue

        if record_type == "turn_context":
            ts = parse_utc_timestamp(record.get("timestamp"))
            if ts is None:
                continue
            active_turn = parse_turn_id(record)
            if active_turn in states:
                start_ms = to_epoch_ms(ts)
                prior_start = states[active_turn]["start_ms"]
                if prior_start is None or start_ms < prior_start:
                    states[active_turn]["start_ms"] = start_ms
                payload = record.get("payload")
                if isinstance(payload, dict):
                    turn_model = payload.get("model")
                    turn_effort = payload.get("effort")
                    if isinstance(turn_model, str) and turn_model.strip():
                        states[active_turn]["model"] = turn_model.strip()
                    if isinstance(turn_effort, str) and turn_effort.strip():
                        states[active_turn]["reasoning_effort"] = turn_effort.strip()
            continue

        if record_type != "event_msg" or not isinstance(record.get("payload"), dict):
            continue

        payload = record["payload"]
        event_type = payload.get("type")
        if event_type == "task_complete":
            if active_turn is not None and active_turn in states:
                target = parse_turn_id(record)
                if not target:
                    target = active_turn
                if target in states:
                    duration = parse_int(payload.get("duration_ms"))
                    if duration is not None:
                        prior = states[target]["complete_ms"]
                        if prior is None or duration > prior:
                            states[target]["complete_ms"] = duration
            elif active_turn is not None:
                # explicit per-file guardrail: only the active turn can close.
                pass
            continue

        if event_type != "token_count":
            continue

        totals = extract_token_totals(payload, "total_token_usage")
        if totals is None:
            if payload.get("info") is None:
                continue
            if active_turn in states:
                states[active_turn]["uncached_valid"] = False
                states[active_turn]["missing"].update(TOKEN_FIELDS)
            previous_pair_valid = False
            continue
        last_usage = extract_token_totals(payload, "last_token_usage")
        info = payload.get("info", {})
        raw_totals = info.get("total_token_usage") if isinstance(info, dict) else None
        raw_last = info.get("last_token_usage") if isinstance(info, dict) else None
        pair_valid = valid_pair(raw_totals)
        deltas = {}
        uses_last = False
        pair_fields = ("input_tokens", "cached_input_tokens")
        reset_fields = [field for field in pair_fields if totals.get(field) is not None
                        and file_totals.get(field) is not None
                        and totals[field] < file_totals[field]]
        pair_reset = bool(reset_fields)
        ambiguous_reset = pair_reset and len(reset_fields) != 2 and not valid_pair(raw_last)

        for field in TOKEN_FIELDS:
            current_total = totals.get(field)
            if current_total is None:
                if active_turn in states:
                    states[active_turn]["missing"].add(field)
                continue

            prior_total = file_totals.get(field)
            reset_last = None
            if isinstance(last_usage, dict):
                reset_last = last_usage.get(field)

            if field in pair_fields and pair_reset:
                delta = reset_last if valid_pair(raw_last) else current_total
                uses_last = valid_pair(raw_last)
            elif prior_total is None:
                delta = reset_last if reset_last is not None else current_total
                if field in ("input_tokens", "cached_input_tokens") and reset_last is not None:
                    uses_last = True
            elif current_total >= prior_total:
                delta = current_total - prior_total
            elif reset_last is not None:
                delta = reset_last
                if field in ("input_tokens", "cached_input_tokens"):
                    uses_last = True
            else:
                delta = current_total

            file_totals[field] = current_total
            deltas[field] = delta

            if active_turn is None or active_turn not in states:
                continue
            state = states[active_turn]
            if state["added"][field] is None:
                state["added"][field] = 0
            if delta >= 0:
                state["added"][field] += delta

        if active_turn in states:
            state = states[active_turn]
            input_delta = deltas.get("input_tokens")
            cached_delta = deltas.get("cached_input_tokens")
            valid = (pair_valid and previous_pair_valid and not ambiguous_reset and
                     (not uses_last or valid_pair(raw_last)) and
                     input_delta is not None and cached_delta is not None and
                     0 <= cached_delta <= input_delta)
            state["uncached_seen"] = True
            if valid:
                state["uncached"] += input_delta - cached_delta
                # Count distinct positive input deltas, never quota heartbeats or
                # repeated cumulative totals. These are not verified model calls.
                state["usage_events"] += int(input_delta > 0)
            else:
                state["uncached_valid"] = False
        previous_pair_valid = pair_valid

    if owner is None:
        add_reason(reasons, "missing rollout owner")
        return []
    if owner != thread_id:
        add_reason(reasons, "rollout ownership mismatch")
        return []

    parsed: List[Dict[str, object]] = []
    for turn_id in selected_turns:
        state = states.get(turn_id)
        if not state:
            continue
        if state["start_ms"] is None:
            continue
        parsed.append(
            {
                "turn_id": turn_id,
                "model": state["model"],
                "reasoning_effort": state["reasoning_effort"],
                "role": role,
                "start_ms": state["start_ms"],
                "complete_ms": state["complete_ms"],
                "added": {field: (None if field in state["missing"] else value)
                          for field, value in state["added"].items()},
                "worker_id": thread_id if is_child else None,
                "uncached_input_tokens": state["uncached"] if state["uncached_seen"] and state["uncached_valid"] else None,
                "usage_events": state["usage_events"] if state["uncached_seen"] and state["uncached_valid"] else None,
            }
        )
    return parsed


def snapshot(codex_home: Path, thread_id: str, now: dt.datetime, worker_observation: Optional[dict] = None) -> Tuple[str, Optional[int], list, List[str]]:
    reasons: List[str] = []
    now_ms = to_epoch_ms(now)

    state_db = latest_state_file(codex_home)
    if state_db is None:
        add_reason(reasons, "missing state database")
        return "unknown", None, [], reasons

    try:
        with sqlite3.connect(f"{state_db.resolve().as_uri()}?mode=ro", uri=True) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            chief = fetch_chief_thread(cursor, thread_id)
            if chief is None:
                add_reason(reasons, "chief thread record unavailable")
                return "unknown", None, [], reasons

            try:
                children = fetch_direct_children(cursor, thread_id)
                child_coverage_unknown = False
            except sqlite3.OperationalError:
                children = []
                child_coverage_unknown = True
    except sqlite3.OperationalError:
        add_reason(reasons, "state database unreadable")
        return "unknown", None, [], reasons

    chief_rollout_value = chief.get("rollout_path")
    if not isinstance(chief_rollout_value, str) or not chief_rollout_value.strip():
        add_reason(reasons, "chief rollout path missing")
        return "unknown", None, [], reasons

    chief_rollout = Path(chief_rollout_value)
    if not chief_rollout.is_absolute():
        chief_rollout = codex_home / chief_rollout
    if not chief_rollout.is_file():
        add_reason(reasons, "chief rollout file missing")
        return "unknown", None, [], reasons

    try:
        owner_id, chief_turn_contexts = load_rollout_owner_and_turns(chief_rollout)
    except OSError:
        add_reason(reasons, "chief rollout unreadable")
        return "unknown", None, [], reasons
    if owner_id is None:
        add_reason(reasons, "chief rollout ownership unreadable")
        return "unknown", None, [], reasons
    if owner_id != thread_id:
        add_reason(reasons, "chief rollout ownership mismatch")
        return "unknown", None, [], reasons

    if not chief_turn_contexts:
        add_reason(reasons, "no readable Chief turn context")
        return "unknown", None, [], reasons

    latest_turn_id, latest_turn_start_ms = max(chief_turn_contexts, key=lambda item: item[1])
    if now_ms < latest_turn_start_ms:
        add_reason(reasons, "checkpoint earlier than latest Chief turn")
        return "unknown", None, [], reasons

    selected_turns: List[Dict[str, object]] = []
    try:
        selected_turns.extend(parse_rollout_turns(
            path=chief_rollout,
            thread_id=thread_id,
            model=str(chief.get("model") or "unknown"),
            effort=str(chief.get("reasoning_effort") or "unknown"),
            role=str(chief.get("agent_role") or "Chief"),
            selected_turns=[latest_turn_id],
            reasons=reasons,
        ))
    except OSError:
        add_reason(reasons, "chief rollout unreadable")
        return "unknown", now_ms - latest_turn_start_ms, [], reasons

    # Preserve the Chief before workers with the same model/effort are grouped.
    if worker_observation is not None and len(selected_turns) == 1:
        worker_observation["uncached_input"] = selected_turns[0]["uncached_input_tokens"]
        worker_observation["chief_usage_events"] = selected_turns[0]["usage_events"]

    for child in children:
        child_id = child.get("id")
        rollout_value = child.get("rollout_path")
        if not isinstance(child_id, str) or not isinstance(rollout_value, str):
            child_coverage_unknown = True
            continue
        child_rollout = Path(rollout_value)
        if not child_rollout.is_absolute():
            child_rollout = codex_home / child_rollout
        if not child_rollout.is_file():
            child_coverage_unknown = True
            continue

        try:
            child_owner, child_turn_contexts = load_rollout_owner_and_turns(child_rollout)
        except OSError:
            child_coverage_unknown = True
            continue
        if child_owner != child_id or not child_turn_contexts:
            child_coverage_unknown = True
            continue
        eligible: List[str] = [
            turn_id
            for turn_id, turn_start_ms in child_turn_contexts
            if latest_turn_start_ms <= turn_start_ms <= now_ms
        ]
        if not eligible:
            continue
        try:
            selected_turns.extend(parse_rollout_turns(
                path=child_rollout,
                thread_id=child_id,
                model=str(child.get("model") or "unknown"),
                effort=str(child.get("reasoning_effort") or "unknown"),
                role=str(child.get("agent_role") or "Worker"),
                selected_turns=eligible,
                reasons=reasons,
                is_child=True,
            ))
        except OSError:
            child_coverage_unknown = True

    if child_coverage_unknown:
        add_reason(reasons, CHILD_COVERAGE_REASON)

    try:
        cli_turns = runpy.run_path(str(Path(__file__).with_name("codex-worker.py")))["cli_turns"]
        selected_turns.extend(list(cli_turns(thread_id, latest_turn_start_ms, now_ms,
                                             [child.get("id") for child in children])))
    except (KeyError, TypeError, ValueError, OSError, RecursionError, ImportError):
        child_coverage_unknown = True
        add_reason(reasons, "independent CLI worker coverage unavailable")

    if not selected_turns:
        add_reason(reasons, "no selected turns in checkpoint window")
        return "unknown", now_ms - latest_turn_start_ms, [], reasons

    groups: Dict[Tuple[str, str], Dict[str, object]] = {}
    if worker_observation is not None:
        worker_observation["count"] = len({turn["worker_id"] for turn in selected_turns if turn.get("worker_id")})
    incomplete = child_coverage_unknown

    for turn in selected_turns:
        model = str(turn.get("model") or "unknown")
        effort = str(turn.get("reasoning_effort") or "unknown")
        role = str(turn.get("role") or "Unknown")
        if model == "unknown" or effort == "unknown":
            incomplete = True
            add_reason(reasons, "model or reasoning effort unavailable for selected turns")
        key = (model, effort)
        group = groups.setdefault(
            key,
            {
                "model": model,
                "reasoning_effort": effort,
                "roles": set(),
                "turn_count": 0,
                "observed_token_turn_count": 0,
                "priced_turns": 0,
                "weighted": [0, 0],
                "active_elapsed_ms": 0,
                "input_tokens": 0,
                "cached_input_tokens": 0,
                "output_tokens": 0,
                "reasoning_output_tokens": 0,
                "total_tokens": 0,
                "uncached_input_tokens": 0,
                "elapsed_complete": True,
                "worker_ids": set(),
                "known_tokens": {field: None for field in (*TOKEN_FIELDS, "uncached_input_tokens")},
            },
        )

        added = turn["added"]
        cost = price_turn(model, added, turn.get("uncached_input_tokens"))
        if cost is not None:
            group["priced_turns"] += 1
            group["weighted"] = [a + b for a, b in zip(group["weighted"], cost)]
        start_ms = turn.get("start_ms")
        complete_ms = turn.get("complete_ms")
        if start_ms is None:
            continue

        has_tokens = any(added.get(field) is not None for field in TOKEN_FIELDS)
        for field in TOKEN_FIELDS:
            value = parse_int(added.get(field))
            if value is None:
                group[field] = None
                incomplete = True
            else:
                known = group["known_tokens"][field]
                group["known_tokens"][field] = value if known is None else known + value
                if group[field] is not None:
                    group[field] += value
        if has_tokens:
            group["observed_token_turn_count"] = int(group["observed_token_turn_count"]) + 1
        uncached = turn.get("uncached_input_tokens")
        if uncached is None:
            group["uncached_input_tokens"] = None
            incomplete = True
            add_reason(reasons, "uncached input unavailable or ambiguous for selected turns")
        else:
            known = group["known_tokens"]["uncached_input_tokens"]
            group["known_tokens"]["uncached_input_tokens"] = int(uncached) if known is None else known + int(uncached)
            if group["uncached_input_tokens"] is not None:
                group["uncached_input_tokens"] += int(uncached)

        if complete_ms is None:
            elapsed = now_ms - int(start_ms)
            incomplete = True
            group["elapsed_complete"] = False
            add_reason(reasons, "active elapsed time is only observed to the pre-final checkpoint")
        else:
            elapsed = max(0, int(complete_ms))
        group["active_elapsed_ms"] = int(group["active_elapsed_ms"]) + elapsed
        group["roles"] = set(group["roles"]) | {role}
        if turn.get("worker_id"):
            group["worker_ids"].add(turn["worker_id"])
        group["turn_count"] = int(group["turn_count"]) + 1

    rows = []
    if any(any(group[field] is None for field in TOKEN_FIELDS) for group in groups.values()):
        add_reason(reasons, "token observations missing or partial for selected turns")
    for group in groups.values():
        roles = sorted(group.pop("roles"))
        group["observed_workers"] = len(group.pop("worker_ids"))
        group["roles"] = roles
        credits, usd = group.pop("weighted")
        group["codex_credits"] = credits / 100_000_000 if group["priced_turns"] else None
        group["api_short_usd"] = usd / 100_000_000 if group["priced_turns"] else None
        group["elapsed_status"] = "complete" if group.pop("elapsed_complete") else "to-checkpoint"
        if group["observed_token_turn_count"] == 0:
            group["token_coverage"] = "unknown"
        elif any(group[field] is None for field in (*TOKEN_FIELDS, "uncached_input_tokens")):
            group["token_coverage"] = "partial"
        else:
            group["token_coverage"] = "observed"
        group["identity_coverage"] = ("unknown" if "unknown" in (group["model"], group["reasoning_effort"]) else "observed")
        rows.append(group)

    wall_time_ms = now_ms - latest_turn_start_ms
    status = "partial" if incomplete else "observed"
    return status, wall_time_ms, rows, reasons


def format_text(rows: List[Dict[str, object]], wall_time_ms: Optional[int], status: str, reason_lines: List[str], workers: Optional[int] = None) -> str:
    lines = [TEXT_PREFIX, f"Wall time: {format_ms(wall_time_ms)} | Status: {status}"]
    lines.append(f"worker={format_optional_int(workers)} (independently confirmed current-turn count)")
    observed = aggregate_tokens(rows)
    if CHILD_COVERAGE_REASON in reason_lines:
        observed["uncached_input_tokens"] = None
    if any(int(row.get("observed_token_turn_count") or 0) for row in rows):
        lines.append(
            "Observed tokens: "
            f"total={format_optional_int(observed['total_tokens'])} "
            f"input={format_optional_int(observed['input_tokens'])} "
            f"cached={format_optional_int(observed['cached_input_tokens'])} "
            f"uncached={format_optional_int(observed['uncached_input_tokens'])} "
            f"output={format_optional_int(observed['output_tokens'])} "
            f"reasoning={format_optional_int(observed['reasoning_output_tokens'])}"
        )
        if any(value is None for value in observed.values()):
            subtotal = known_token_subtotal(rows)
            lines.append("Known token subtotal (partial): " + " ".join(
                f"{label}={format_optional_int(subtotal[field])}" for label, field in (
                    ("total", "total_tokens"), ("input", "input_tokens"),
                    ("cached", "cached_input_tokens"), ("uncached", "uncached_input_tokens"),
                    ("output", "output_tokens"), ("reasoning", "reasoning_output_tokens"))))
    lines.append(
        "Source: local-codex-event-telemetry | Coverage: pre-final-checkpoint "
        "(final response and later telemetry are excluded)"
    )
    for row in sorted(rows, key=lambda item: (item["model"], item["reasoning_effort"])):
        elapsed_ms = int(row["active_elapsed_ms"])
        lines.append(
            f"{row['model']}/{row['reasoning_effort']}: "
            f"roles={','.join(row['roles'])} turns={row['turn_count']} "
            f"observed_workers={row['observed_workers']} "
            f"token_coverage={row['token_coverage']} identity_coverage={row['identity_coverage']} "
            f"observed_token_turns={row['observed_token_turn_count']} "
            f"input={format_optional_int(row['input_tokens'])} "
            f"cached={format_optional_int(row['cached_input_tokens'])} "
            f"uncached={format_optional_int(row['uncached_input_tokens'])} "
            f"output={format_optional_int(row['output_tokens'])} "
            f"reasoning={format_optional_int(row['reasoning_output_tokens'])} "
            f"total={format_optional_int(row['total_tokens'])} "
            f"active_elapsed={format_ms(elapsed_ms)} ({row['elapsed_status']}) "
            f"priced={row.get('priced_turns', 0)}/{row['turn_count']} {price_text(row)}"
        )
        if any(row[field] is None and row["known_tokens"][field] is not None for field in (*TOKEN_FIELDS, "uncached_input_tokens")):
            lines.append("  known contributions (partial; additional usage unknown): " +
                         " ".join(f"{field}={format_optional_int(row['known_tokens'][field])}" for field in (*TOKEN_FIELDS, "uncached_input_tokens")))

    costs = cost_summary(rows, status)
    label = "subtotal" if costs["coverage"] == "partial" else "estimate"
    lines.append(f"Standard {label} ({RATE_DATE}, {costs['coverage']}, priced "
                 f"{costs['priced_turns']}/{costs['turns']} observed turns): {price_text(costs)}")
    if reason_lines:
        for index, reason in enumerate(reason_lines, start=1):
            lines.append(f"Reason {index}: {reason}")

    lines.append("Input includes cache, output includes reasoning. Active time can overlap. Estimates exclude speed and plan adjustments.")
    return "\n".join(lines)


def format_json(rows: List[Dict[str, object]], wall_time_ms: Optional[int], status: str, reason_lines: List[str], workers: Optional[int] = None) -> str:
    observed = aggregate_tokens(rows)
    if CHILD_COVERAGE_REASON in reason_lines:
        observed["uncached_input_tokens"] = None
    payload = {
        "status": status,
        "wall_time_ms": wall_time_ms,
        "metadata_source": METADATA_SOURCE,
        "coverage": COVERAGE,
        "workers": workers,
        "observed_tokens": observed,
        "reference_cost": cost_summary(rows, status),
        "results": rows,
    }
    if any(value is None for value in observed.values()) and any(
        int(row.get("observed_token_turn_count") or 0) for row in rows
    ):
        payload["known_token_subtotal"] = known_token_subtotal(rows)
    if reason_lines:
        payload["reasons"] = reason_lines
    return json.dumps(payload, indent=2, sort_keys=True)


def main() -> int:
    args = parse_args()
    codex_home = resolve_codex_home(args.codex_home)
    thread_id = args.thread_id or os.environ.get("CODEX_THREAD_ID") or os.environ.get("CODEX_SESSION_ID")
    now = parse_utc_timestamp(args.now) if args.now else dt.datetime.now(tz=UTC)
    observation = {}
    if codex_home is None or not thread_id or now is None:
        status, wall_time_ms, rows = "unknown", None, []
        reasons = ["codex home unavailable" if codex_home is None else
                   "thread id unavailable" if not thread_id else "invalid --now timestamp"]
        if args.workers:
            add_reason(reasons, "confirmed worker usage coverage unknown")
    else:
        status, wall_time_ms, rows, reasons = snapshot(codex_home, thread_id, now, observation)
        if args.workers is None:
            add_reason(reasons, "current-turn worker count not independently confirmed")
        elif args.workers != observation.get("count", 0):
            add_reason(reasons, "confirmed worker count differs from recorded telemetry; worker usage coverage unknown")
        if status == "observed" and args.workers != observation.get("count", 0):
            status = "partial"

    render = format_text if args.format == "text" else format_json
    output = render(rows, wall_time_ms, status, reasons, args.workers)
    events = observation.get("chief_usage_events")
    if args.format == "text":
        output += f"\nChief usage events: {format_optional_int(events)} | calls: unknown"
    else:
        output = json.dumps({**json.loads(output), "chief_usage_events": events, "chief_calls": None}, indent=2)
    if args.record_turn:
        measures = {key: observation.get(key) for key in ("uncached_input", "chief_usage_events")}
        measures["elapsed_s"] = wall_time_ms / 1000 if wall_time_ms is not None else None
        costs = cost_summary(rows, status)
        if costs["priced_turns"]:
            measures["reference_cost"] = {k: costs[k] for k in ("rate_date", "coverage", "codex_credits", "api_short_usd")}
        try:
            record = runpy.run_path(str(Path(__file__).with_name("quality-summary.py")))["main"]
            quality = record(["--record", *args.record_turn], measures)["status"]
        except (KeyError, ValueError, OverflowError, RecursionError, OSError, RuntimeError, ImportError):
            quality = "unconfirmed"
        if args.format == "text":
            output += f"\nLocal quality record: {quality}"
        else:
            output = json.dumps({**json.loads(output), "quality_record": quality}, indent=2)
        if quality == "unconfirmed":
            print(output)
            return 1
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
