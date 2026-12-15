# Quality checks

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

## Optional local comparison

Use the same task kind, risk, acceptance criteria and follow-up rules across cohorts. Record actual outcomes in the [local task record](../../../tasks/TEMPLATE.md). For a comparison, pass one anonymous JSON array per cohort to [quality-summary.py](scripts/quality-summary.py) on standard input. Supply one row per task including failed attempts in its totals. Do not include identifiers, paths or prose.

```json
[
  {"case":1,"outcome":"first","rework":false,"review":"clear","evidence":[2,2],"days":7,"recurred":false,"elapsed_s":50,"chief_calls":3},
  {"case":2,"outcome":"later","rework":true,"review":"finding","evidence":[3,3],"days":2}
]
```

- Require a unique positive local ordinal `case` and `outcome` of first acceptance, later acceptance, rejection or undecided (`first`, `later`, `rejected`, `pending`). Only resolved tasks enter first-pass and rework rates.
- Optional fields may be null. `rework` means a return for the same defect before acceptance. `review` is `finding` for at least one confirmed actionable finding, `clear` for none after review or `pending` while unresolved. Omit if unreviewed. Report the share of assessed reviews with findings, never reward finding volume.
- `evidence` counts met versus required checks. Reopen any accepted claim with a known gap. `days` counts completed observation days after acceptance. `recurred` refers to the same defect during the first seven days. Include only observations covering that window. Keep severe escapes and open gaps visible in the record.
- Report medians of observed wall seconds and Chief calls on resolved tasks. Supply `cost` only for observed, non-overlapping costs in one unit. Cost per acceptance includes failed work and needs complete cost and outcome coverage. A rate is null when its denominator is zero. The local summary never fetches usage or estimates billing.

Prefer fewer verified defects and less rework at comparable coverage. Inspect severe misses individually. Do not promote a route from a small pilot, a raw acceptance rate or token counts alone.
