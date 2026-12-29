# Quality checks

> Archived routing policy. Model selection is paused. See [active research methods](../../../docs/skill-coordination.md).

For substantive work, freeze one claim, its acceptance authority, a credible failure and the observation that distinguishes them. Reuse an existing test if it can detect the failure. For code, exercise the actual interface on a boundary or failure input and check the resulting state. For research, name a rival explanation, a contrasting prediction and the smallest permitted test. Report what remains unresolved. A proposed experiment is not an observed result.

## Independent review

Choose one focus in the same Reviewer slot. Challenge the claim even if the implementation follows the specification.

| Focus | Question | Independent evidence |
| --- | --- | --- |
| Implementation (default) | Does the delivered behavior meet the contract? | Reproduce a boundary, regression or failure through the real entry. |
| Method | Would a correct implementation answer the intended question? | Trace a key assumption, estimand or objective to its observable. Test a plausible alternative. |
| Counterexample | Can a wrong result still pass? | Give a minimal witness, its prediction and the check that rules it in or out. |

Keep known checks direct. Use Sol/high for ordinary independent review. When interactions require deep method or counterexample review, record why and select the [approved subtype](host-model-routing.md#canonical-task-kind-matrix). A routine defect returns to the writer. A missing test or a rejected ticket gives no reason to escalate. Only an independently established Sol coherence shortfall can enter the [Astra decision gate](host-model-routing.md#capability-gates) as a separate decision in the same role. Never combine an Astra request with a deep Sol subtype. Keep S3/S4 review independent and S4 acceptance human.

Record confirmed findings separately from open concerns. A failed required check blocks the affected claim. Report test results, review and the authorized acceptance decision separately.

## Local comparison

Keep one anonymous row per substantive task where local writes are allowed. Use the same kind, risk, acceptance criteria and follow-up rules for comparisons. Keep a unique positive case number in the [local record](../../../tasks/TEMPLATE.md). Include failed attempts in totals. Never infer acceptance, review or recurrence from exit codes. Omit unavailable fields. No identifiers, paths or prose.

For single-turn Codex work, include the outcome in the final resource command. Example from the Skill directory with a confirmed zero workers and two met checks.

```sh
printf '%s\n' '{"case":1,"outcome":"first","rework":false,"evidence":[2,2]}' |
  python3 scripts/codex-task-resource-snapshot.py --workers 0 --format text --record-turn code-edit S1 0.12.1 refreshed
```

The adapter supplies elapsed seconds, Chief uncached input and positive input-delta events before grouping workers. Repeated totals do not add events. `chief_usage_events` is a proxy. Supply `chief_calls` only with independent call evidence. Keep task totals separate from partial-turn readings.

Use [quality-summary.py](scripts/quality-summary.py) with the same four arguments after the operation. Choose a routing kind or `engineering`, `research`, `release`, `audit`, then risk S1–S4, policy version and [adoption](operations-and-lifecycle.md#policy-freshness-and-usage-cohorts) (`current`, `refreshed`, `stale`, `mixed`, `unknown`).

- `--record` takes one object on stdin for multi-turn or other-host work. Supply only measured totals. Exact replays are harmless. A conflicting case fails.
- `--summary` with no group returns one report per local cohort in a single read. Supply the four arguments to select one. `--follow-up` takes e.g. `{"case":1,"days":7,"recurred":false}` on stdin after actual follow-up. Never assume silence means no recurrence.
- Storage stays private under `~/.bounded-freedom` on POSIX. Without arguments the tool summarizes a supplied JSON array in memory, including on hosts without local persistence.

- Require a unique positive local ordinal `case` and `outcome` of first acceptance, later acceptance, rejection or undecided (`first`, `later`, `rejected`, `pending`). Only resolved tasks enter first-pass and rework rates.
- Optional fields may be null. `rework` means a return for the same defect before acceptance. `review` is `finding` for at least one confirmed actionable finding, `clear` for none after review or `pending` while unresolved. Omit if unreviewed. Report the share of assessed reviews with findings, never reward finding volume.
- `evidence` counts met versus required checks. Reopen any accepted claim with a known gap. `days` counts completed observation days after acceptance. `recurred` refers to the same defect during the first seven days. Include only observations covering that window. Keep severe escapes and open gaps visible in the record.
- Top-level medians cover resolved tasks. `usage` includes pending observations, even measured zeros. `standard_estimates` groups [weighted subtotals](resource-receipt.md#weighted-standard-estimates) by rate date, including pending work. Missing coverage stays explicit.
- Supply `cost` only for measured, non-overlapping costs in one unit. Cost per acceptance requires complete cost and outcome coverage including failures. The tool keeps estimates out of this metric.

Prefer fewer verified defects and less rework at comparable coverage. Inspect severe misses individually. Do not promote a route from a small pilot, a raw acceptance rate or token counts alone.
