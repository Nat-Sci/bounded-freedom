#!/usr/bin/env python3
"""Summarize one anonymous cohort of comparable work from stdin. See quality.md."""

import json
import math
import statistics
import sys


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


def summarize(rows):
    require(isinstance(rows, list) and rows)
    seen = set()
    accepted = 0
    passed = required = evidence_tasks = accepted_gaps = 0
    first, repeat, repaired, useful = [], [], [], []
    measures = {"elapsed_s": [], "chief_calls": [], "cost": []}
    fields = {"case", "outcome", "rework", "review", "evidence", "days", "recurred", *measures}
    for row in rows:
        require(isinstance(row, dict) and row.keys() <= fields)
        case, outcome = row["case"], row["outcome"]
        require(type(case) is int and case > 0 and case not in seen)
        seen.add(case)
        require(outcome in ("first", "later", "rejected", "pending"))
        if outcome != "pending":
            first.append(outcome == "first")
        ok = outcome in ("first", "later")
        accepted += ok
        rework = row.get("rework")
        require(rework is None or type(rework) is bool)
        require(not (rework and outcome == "first"))
        if outcome != "pending":
            repaired.append(rework)
        review = row.get("review")
        require(review in (None, "finding", "clear", "pending"))
        if review in ("finding", "clear"):
            useful.append(review == "finding")
        if row.get("evidence") is not None:
            values = row["evidence"]
            require(isinstance(values, list) and len(values) == 2 and all(type(v) is int for v in values))
            met, total = values
            require(0 <= met <= total and total > 0)
            evidence_tasks += 1
            if ok and met < total:
                accepted_gaps += 1
            passed += met
            required += total
        days, recurring = row.get("days"), row.get("recurred")
        require(days is None or (ok and type(days) is int and days >= 0))
        require(recurring is None or (days is not None and type(recurring) is bool))
        if days is not None and days >= 7:
            repeat.append(recurring)
        for field, samples in measures.items():
            value = row.get(field)
            if value is not None:
                require(type(value) in (int, float) and math.isfinite(value) and value >= 0)
                require(field != "chief_calls" or type(value) is int)
                if outcome != "pending" or field == "cost":
                    samples.append(value)

    recurrence = ratio(repeat)
    costs = measures.pop("cost")
    complete = len(costs) == len(first) == len(rows)
    return {
        "tasks": len(rows), "accepted": accepted, "pending": len(rows) - len(first),
        "first_pass": ratio(first), "same_defect_rework": ratio(repaired),
        "review_with_finding": ratio(useful), "recurrence_7d": recurrence,
        "followup_unknown_or_pending": accepted - recurrence["eligible"],
        "required_evidence": fraction(passed, required),
        "tasks_with_evidence_counts": evidence_tasks, "accepted_with_known_gaps": accepted_gaps,
        "cost_coverage": len(costs),
        "cost_per_acceptance": math.fsum(costs) / accepted if complete and accepted else None,
        **{k: {"observed": len(v), "median": statistics.median(v) if v else None}
           for k, v in measures.items()},
    }


if __name__ == "__main__":
    try:
        result = summarize(json.load(sys.stdin, object_pairs_hook=unique_object))
        print(json.dumps(result, allow_nan=False))
    except (KeyError, ValueError, OverflowError, RecursionError):
        print(json.dumps({"error": "invalid_cohort"}))
        sys.exit(1)
