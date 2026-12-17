# Per-turn resource receipt

After tools or actual worker activity, including status, end the final reply with one `TASK RESOURCE SNAPSHOT` after any `ROUTE END`. Skip for pure text alone. Never launch a model to count usage.

On Codex run [the adapter](scripts/codex-task-resource-snapshot.py) last with `--format text`. Pass `--workers N` only for a confirmed current-turn count, including zero. Other hosts use authoritative turn evidence or unknown. Portable hosts need this rule in an always-loaded layer.

For a single-turn substantive task, use [`--record-turn`](quality.md#local-comparison) on that same invocation where local recording is permitted. A failed write preserves the receipt and reports `unconfirmed`. Inspect the local outcome before retrying. Never remeasure a changed window as the same observation.

- One row per observed runtime model/effort. Label roles and shared pairs, input, cached and uncached input, output, reasoning and total. Cache is part of input, reasoning part of output.
- Report worker count, coverage (observed, partial or unknown), scope and gaps. Missing data is unknown, including launched workers with no usage. Plans and historical threads cannot establish current usage.
- Independent CLI workers need a turn event or a verified same-session delta without overlap. Never add lifetime or resume totals. Count each turn once.
- Separate wall time from overlapping active times. This pre-final checkpoint excludes the final reply and later events. It cannot establish billing or savings.
