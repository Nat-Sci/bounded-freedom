# Per-turn resource receipt

> Archived routing policy. Model selection is paused. See [active research methods](../../../docs/skill-coordination.md).

After tools or actual worker activity, including status, end the final reply with one `TASK RESOURCE SNAPSHOT` after any `ROUTE END`. Skip for pure text alone. Never launch a model to count usage.

On Codex run [the adapter](scripts/codex-task-resource-snapshot.py) last with `--format text`. Pass `--workers N` only for a confirmed current-turn count, including zero. Other hosts use authoritative turn evidence or unknown. Portable hosts need this rule in an always-loaded layer.

For a single-turn substantive task, use [`--record-turn`](quality.md#local-comparison) on that same invocation where local recording is permitted. A failed write preserves the receipt and reports `unconfirmed`. Inspect the local outcome before retrying. Never remeasure a changed window as the same observation.

- One row per observed runtime model/effort. Label roles and shared pairs, input, cached and uncached input, output, reasoning and total. Cache is part of input, reasoning part of output.
- Report worker count, coverage (observed, partial or unknown), scope and gaps. Missing data is unknown, including launched workers with no usage. Plans and historical threads cannot establish current usage.
- When token coverage is incomplete, the known-token subtotal sums known contributions by model/effort. Strict observed totals remain unknown where any selected contribution is missing. A missing subtotal field remains unknown. An observed zero remains zero. Cached input and reasoning output are included in their respective totals.
- Separate wall time from overlapping active times. `pre-final-checkpoint` excludes the final reply and later events. `chief_usage_events` counts positive input deltas. Only independent call evidence can establish `chief_calls`.

## CLI workers

The [launcher](scripts/codex-worker.py) returns `role`, `planned`, `actual`, `fallback`, `policy_freshness`, `launched`, `usage` and `recorded`. Check `status` and any `reason`. Only use a verified `returned` result, checking `truncated` for gaps. A blocked result can still consume tokens. A missing startup signal leaves launch unconfirmed.

The adapter merges private numeric receipts for fresh CLI turns in this Chief's window. A native child takes precedence. If `recorded` is false or a different launcher was used, reconcile only a verified non-overlapping turn delta. Never add a session total or repeat an already covered worker.

## Weighted Standard estimates

Report each model's contribution and the combined `reference_cost`. Multiply uncached input, cached input and output separately by the model's per-million rates. Sum the products and divide by one million. Count reasoning once within output. Keep useful cached input in the comparison.

The [rate table](scripts/codex-task-resource-snapshot.py) uses the 2026-12-17 [Codex Standard credit card](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business) and [API Standard short-context pricing](https://developers.openai.com/api/docs/pricing). Report `codex_credits` and `api_short_usd` separately. Actual billing can vary with speed, context, cache writes, plan and promotions.

Include priced versus observed turns. Missing prices or usage leave a labeled subtotal (`partial`) or `unknown`. No price inference from another model, quota, token volume or effort.
