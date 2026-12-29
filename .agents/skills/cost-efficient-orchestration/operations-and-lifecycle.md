# Operations, lifecycle, and recovery

> Archived routing policy. Model selection is paused. See [active research methods](../../../docs/skill-coordination.md).

Use the relevant section for delegation, retries, deployment, compaction or closure. Keep one evidence record for meaningful decisions. Skip empty fields.

## Freeze and budget

Before substantial work freeze objective, task kind/output, accepted inputs, active rules, scope, permissions/prohibitions, observable acceptance/checks, stop conditions, unresolved choices, and next safe action. Resolve specification conflicts before delegation.

Select only needed Scout (facts), Builder (accepted-boundary integration), Coder (implementation Writer), and Reviewer (independent evidence). Start with no workers. When delegation adds value use at most four open threads, one per canonical role. Effective capacity is `min(policy maximum, actual host limit)`, or unknown. Queue dependencies and reserve feasible mandatory review; capacity cannot waive independent review. No nested delegation, duplicate units, or overlapping writer turns; one active writing owner.

Budget one initial launch per selected role, at most four initial attempts, normally zero and at most one declared same-role replacement for the whole task. Do not fill unused slots.

Each ticket names contract, task kind/assurance, requested model AND effort/reason, effective permissions, exact owned files/interfaces, accepted integration boundary/inputs, roster/current writer, observable checks, return boundary, stop conditions, and remaining budget. Workers receive only the bounded context. Update the existing evidence index after freeze and meaningful phases with worker state, changed artifacts/version or fingerprint when practical, checks/outcomes, gaps, repair owner, next action. [Host routing](host-model-routing.md#codex-launch-adapters) owns launch support, configured/runtime comparison, and mismatch handling.

## Milestone consolidation

Before the next substantial milestone, scope expansion, or goal/method/artifact-interface change, seal the prior boundary or mark it `incomplete` with missing checks/review/blocking questions. `verified` requires declared checks and applicable review; `accepted` requires an authorized recorded decision, explicit human acceptance for S4. A successful command alone is not acceptance. Retain failed/negative evidence; defer unrelated questions.

Keep a compact index: milestone scope/status; artifact/code/data/configuration version/fingerprint; checks and acceptance evidence; relative source pointers; frozen decision/promoted rule and its scope; deferred items; tooling decision; next bounded handoff/writer. Source artifacts stay authoritative. Do not paste logs/code/host histories/transcripts; keep incidental sensitive logs local/ignored or redact before retention.

Promote rules only within evidence-supported scope, never universalize one project's scientific result. For repeated stable transformations choose `reuse`, `extract`, `defer`, or `not-needed`. Extract only within authorization, with input/output contract, errors/limits, and verification; an existing-tool extension or tested script may suffice. No mandatory new tool/framework.

Next packets carry frozen objective/current rules, accepted facts/pointers, active artifact version, validation, unresolved decisions, next action. Retire bulky logs/inactive context from packets, not user data. Summaries neither compact host context nor reload stale policy; use actual host compaction or an authorized compact fresh handoff.

When new evidence/version invalidates a premise, explicitly reopen only the affected boundary, identify invalidated conclusions, and preserve historical acceptance/evidence. Do not rerun unrelated completed work by default. Consolidation never authorizes deletion/overwrite of user data, auto-archive, force-add of ignored records, auto-commit, or publishing. Shared documentation must not link ignored personal records.

## Resource snapshot

[The entry](PAUSED.md#pre-final-resource-receipt) owns the single telemetry pass. Keep measured usage separate from reference prices. Never estimate missing tokens.

## Policy freshness and usage cohorts

At a safe boundary, settle any writer, outstanding side effect and mandatory review first. Preserve the original goal, constraints, context, accepted evidence, pending decisions and next action. Never interrupt a run, restart a host or replay a mutation to refresh policy.

Use [the probe](scripts/codex-runtime-metadata.sh) with `--checkpoint`. The first line is runtime JSON. Handle the result once.

- `current` means the task started under the matching deployment. Keep the receipt. An authoritative host reload can also establish currency.
- `read_and_reconcile` supplies the deployed bootstrap and dispatcher for older tasks, including same-second starts. Read them and reopen only the active method and affected controls. Check conflicts with higher-priority instructions, existing ownership, permissions and scientific gates before the next unit. If compatible, record version, scope, decision and the local checkpoint key, then report `host=stale / phase=refreshed`. Hold conflicting work for resolution.
- For the same retained decision use `--checkpoint "$ack"` with that local key. `ack_matched` skips reprinting the entry. It checks the caller's acknowledgement against thread, start, deployment and source. It cannot prove a host reload. Drop the key if the decision or context was lost.
- `unverified` or missing evidence leaves adoption unknown. Source drift stays stale. Do not apply an unverified update. Keep existing safe work and resolve deployment separately. A new child alone cannot refresh its parent.

Count a task spanning different policies or a new child of an unverified parent as `mixed`. Keep refreshed phases separate from fresh starts. Never backdate adoption.

Usage comparisons declare machine/host scope, project filter, deployment boundary, cohort, actual-launch evidence, internal auto-review separately, and token coverage. Planned/attempted/rejected/blocked routes are not actual launches; launch counts are not token use. Historical tokens/cost stay unavailable without full privacy-safe authoritative ledger coverage.

## Worker lifecycle

Track `planned -> running -> done | attention -> closed`; a return (`done`) is not acceptance. Inspect observable state, verify returns, close only completed work through supported controls. Do not edit host state or equate stored relationships with live processes. Without close support record `host_close=unsupported`, separating acceptance/completion from closure; never archive user tasks.

Before work, launch adapter and ticket must agree on contract, kind, model/effort, permissions, scope, roster/writer, and acceptance. Unknown runtime cannot prove routing success. Reuse only within fitting capability, ownership, and evidence boundaries. Model/effort change needs real supported control or a declared same-role replacement; compact fresh context must be a real handoff.

Confirmed termination or rejected launch requires partial-side-effect and writer-state inspection before handoff. Confirm predecessor stopped; timeout/unknown never permits replacement. Failed attempts consume budget; replacements cannot overlap or hide in another role.

Ordinary repair stays with the fitting writer under scope, availability, sandbox, attempt, and timeout controls. Transfer only by explicit handoff, not failure alone. Stop after two materially different failed attempts and return evidence to Chief; reuse grants neither unlimited retries nor broader ownership.

## Timeout and retry

Timeout means unknown. Classify operation and inspect observable state; continue when effect is visible. Within allowance, retry read-only or proven-idempotent work once, reusing an idempotency key if provided. Never retry ambiguous mutation. For worker wait timeout poll the same worker/status; no replacement. Record operation class, state check, retries, disposition.

## Resume and completion

Routine already-reviewed deployment uses one [deploy-verify.py](../../../scripts/deploy-verify.py) batch (`--check` by default, explicit `--apply`). Unchanged S1 deployment requires neither an obligatory Reviewer nor another whole-policy/model smoke cycle; preserve S3/S4 gates. Only changed launch behavior or unknown discovery requiring live evidence calls for a necessary fresh-context live-route check, scoped independently from static file consistency. File checks never establish loaded-policy/runtime match.

After interruption/compaction re-read applicable instructions/record; inspect actual diffs, artifacts, external status, worker state, and retry counters. Resume only recorded next safe action. Authorized commits may anchor recovery but cannot substitute for evidence.

Use [targeted acceptance/rechecks](hierarchical-routing.md#balanced-gate-and-direct-work). Finish when meaningful planned verification answers the claim; no wording-mirror checks or unchanged reruns without evidence need. Authorized in-scope work needs no fresh conversational permission; sandbox escalation still applies.

## One terminal receipt

Before a second inspection of the same unit, identify the missing decision. Route a separable search, edit or review to one owner. Give them the boundary, artifact and failing condition. Accept one return with the version, observation, coverage and unresolved decision. Do not repeat their full search or tests.

If the project lacks a combined validator, feed an approved JSON array of foreground argument arrays to [check-batch.py](scripts/check-batch.py) on stdin. Use only trusted, bounded, repeatable checks whose exit code asserts the expected behavior. No shell text, untrusted manifests, writes to production, interactive commands or background work. The helper inherits caller permissions, suppresses command output and stops at the first failure. Use the returned one-based index to inspect only that check. A lost receipt requires the usual side-effect check. Keep claim-specific evidence when exit codes alone are insufficient.

- Give fixed tests, remote confirmation, installation and file verification to the native tool. Use the [staged release](../../../README.md#staged-package-release) for the authorized actions and affected suites. If review or measurement must precede publication, freeze the tree first and reuse its passing evidence at publication. The installer suite already exercises the routing and resource tests. Publish and confirm the remote before applying a requested local update.
- Combine evidence lookup, computation and live checks for one decision. Preserve the minimum per-run evidence in an approved local artifact at measurement time. Index its relative location, variant labels, operation, units, repeat count and digest. Resume from those inputs and the project's trusted checker. Keep raw records, attempted locations and intermediate diagnostics inside the tool. For paired preview measurements use the [timing and runtime verifier](timing-runtime.md). Report historical and live versions separately. Missing or conflicting evidence returns one incomplete result with the affected check identified. Startup probes and resource accounting have their own receipts.
- Start the command once. Wait inside the same tool execution when possible. On Codex with `functions.exec`, keep polling the same process session inside the awaited tool call, buffer output, and surface only the terminal receipt. If the host yields the executor, resume the same handle. Apply the timeout rules if the handle or terminal result is lost.
- Chief accepts the bound result once. Read additional evidence for a failed, incomplete, or changed acceptance claim. Keep useful decisions and context in the active session and leave bulky raw outputs in tool-side evidence. When measuring comparable runs, record Chief model calls and unhit input through the same checkpoint, alongside output, elapsed time and cache coverage.
