# Experiment decisions

## Find and compare

Before proposing or launching work, name the question, contrast and decision it would change. Respect the permitted search scope. With supplied material only, ask for a missing pointer or mark the check pending.

1. Start at the project's index, accepted baseline or latest decision. Follow links to completed, failed, superseded and active runs. Search by method aliases, version, arm names, metric and intervention. Reuse a current verified pointer instead of replaying logs.
2. Inspect the authoritative summary, table or manifest. Check code and data versions, cohort and split, seed or repeats, checkpoint, preprocessing, controls, intervention stage, evaluation time, units and aggregation as relevant. Verify completion and recorded integrity. For a difference of effects, locate the paired contrast and its direction. Similar numbers, filenames and intervals from individual arms cannot establish that contrast.
3. Return a relative source and exact field or row, the matching conditions, uncertainty, and what remains unanswered. Keep negative results. Report conflicting, inaccessible or incomplete evidence and the search boundary. A miss leaves the question open.

For a large permitted aggregate JSON object, [result-keys.py](../scripts/result-keys.py) can locate matching key paths without printing values. Set `HELPER` to the script location. From the project root supply a relative file and terms. The optional digest must come from a trusted manifest.

```sh
python3 "$HELPER" results/summary.json paired contrast --sha256 "$EXPECTED_DIGEST"
```

Search only summaries with shareable keys. The helper skips array contents and stops at a bounded shortlist. Inspect the relevant aggregate separately. Equivalent project tools work too.

## Decide

| Evidence | Action |
| --- | --- |
| Completed and comparable | Reuse the finding. Skip duplicate runs even when the result is null. |
| Existing outputs suffice | Derive only the missing comparison within authorized scope. Label it derived and link its inputs. |
| Active, failed, conflicting or uncertain | Check the run or failure record first. Keep the state unresolved until verified. Avoid parallel restarts. |
| Different condition or genuine gap | Preserve the prior result for its scope. Identify the smallest discriminating change, expected alternatives and acceptance criterion. |
| Independent replication requested | State what independence requires. Retain prior evidence as the comparator. |

A recommendation grants no execution authority. Never overwrite sealed results.

## Record

For consequential decisions append to the project's existing record when authorized. In read-only work return the entry in the answer. Keep it short.

- Date and question, plan or run version, what results were visible and whether timing is known.
- Evidence pointer and status, chosen action, rejected alternative and reason, remaining trade-off.
- Comparisons retained, missing check and reopening condition. Link any superseded decision. Mark outcome-driven changes exploratory and preserve the original plan.
