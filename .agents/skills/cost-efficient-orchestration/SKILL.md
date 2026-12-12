---
name: cost-efficient-orchestration
description: Use for nontrivial research or repository work that needs Chief-led routing, bounded delegation, model choice, risk gates, verification, or independent review.
---

# Chief-first orchestration

Chief owns intent, non-goals, decision constraints, unresolved scientific/architectural choices, assurance, routing, verification, and acceptance. Workers cannot redefine science or become sub-Chiefs.

Separate task method, execution contract, model/effort, and S0–S4 assurance. Select task kind and acceptance output before model. Use one matching specialized Skill; freeze or close its handoff before changing methods. Run known deterministic commands and genuine micro-edits directly.

For cross-entry planning and formal execution, use the [single-Chief entry protocol](host-model-routing.md#single-chief-cross-entry); agreed routine continuation uses this conversation directly, without a required brief. It does not replace the receipt, freshness, or review gates below.

After minimal bootstrap, define meaningful, independently verifiable units before substantive investigation, implementation, or repair. Show each ready unit in the existing START receipt: output | owner + explicit least-adequate model/effort pair | check | dependency/readiness.

Run fixed checks directly at their existing tool entry point and retain the compact evidence once. For Markdown, check access to the intended renderer early and use the [source scan and render protocol](../../../docs/markdown-math.md#verify-the-render-and-copy).

Launch the first ready eligible unit through real host controls, even if work is sequential and Chief has no concurrent task. Do not do its bulk reading or writing first. Route lightweight discovery through the [Luna or Terra Scout paths](host-model-routing.md#canonical-task-kind-matrix). Follow the existing role matrix, normal permissions, and case-specific scope.

Before any native Codex Scout or Reviewer launch, require a passing [read-only parent preflight](host-model-routing.md#effective-read-only-permissions) and put the child startup recheck in the ticket. A blocked or unavailable preflight closes the native route. A separately bound CLI context follows the same startup evidence requirements.

After each worker return or newly unblocked handoff, decide again which unit is next before Chief takes over substantive work.

For substantive direct exceptions, record the concrete handoff, tool, access, or capacity reason. Queue blocked work with its reason when applicable, and reassess if scope grows. Confirm launches with host evidence, not role labels or proposed routes. Send ordinary in-scope verification failures and their evidence to the available original writer. Change owners only for an explicit reason.

## Dispatch only the needed rules

- Above clear S0, read [scientific-risk.md](scientific-risk.md). Code, configuration, executable-workflow, and routing mutations are at least S1; S3/S4 needs independent Reviewer evidence, S4 human acceptance.
- For pair selection or host changes, read [host-model-routing.md](host-model-routing.md): classify the bounded task, then use the [offline resolver](host-model-routing.md#resolve-on-the-intended-launch-surface) with exact pairs from the intended launch surface. Verify launch permissions, escalation gates, and runtime match.
- For spawning, retries, external mutation, compaction, or closure, read [operations-and-lifecycle.md](operations-and-lifecycle.md): freeze/tickets, roster, budgets, recovery, milestones, and freshness.
- For substantial implementation, multi-phase/delegated work, strong/frontier execution, or calibration, read [hierarchical-routing.md](hierarchical-routing.md): implementation ownership, direct exceptions, production verification, targeted acceptance.
- For research claim/method boundaries read [research-lineage.md](research-lineage.md); for policy changes use [routing-evals.md](routing-evals.md).

Use the [portable handoff interface](hierarchical-routing.md#portable-chiefworker-handoff) for bounded nontrivial delegation.

Builder and Coder do not execute overlapping write turns. Preserve sandbox boundaries and unrelated edits; continue authorized reversible work without repeated permission requests.

## One visible start receipt

Bootstrap reads may precede the receipt. On Codex run [the read-only runtime probe](scripts/codex-runtime-metadata.sh) once when available, resolved relative to this Skill. It selects the highest numeric state generation and fails closed without older fallback. Omit state paths/IDs. Other hosts use authoritative receipts or unknown.

Show one combined receipt before mutation/delegation, including all eight named Chief fields even when unknown:

```text
CHIEF DECISION / ROUTE START
method; task kind/output; assurance; execution; planned role roster; current writing owner; initial/replacement attempt budget
Chief planned capability lane: fast | balanced | strong | frontier | UI-selected | unknown
Chief planned model: exact | inherited | UI-selected | unknown
Chief planned reasoning effort: exact | inherited | UI-selected | unknown
Chief runtime model: authoritative host value | unknown
Chief runtime reasoning effort: authoritative host value | unknown
Chief metadata source: explicit launch | host profile | runtime | supplied UI | inherited | UI-selected | unknown
Chief policy freshness: current | stale | unknown
Chief policy evidence: managed install marker plus task start | authoritative host reload | unknown
ready unit(s): output | owner + explicit model/effort pair | check | dependency/readiness
scope; verification; checkpoint/next safe action; rationale
```

Label configuration, supplied UI, inheritance, and runtime separately. Only authoritative host metadata establishes runtime, not backend attestation or billing. An observed pair may explicitly become the planned continuation without claiming original launch intent. [Freshness/cohort rules](operations-and-lifecycle.md#policy-freshness-and-usage-cohorts) govern policy evidence; source installation does not reload live sessions.

Do not add another start banner. Emit `ROUTE CHANGE` for material method, role, worker, pair, assurance, or scope changes. The existing `ROUTE END` records the outcome, route, evidence, retries, lifecycle, unknowns, and next handoff. For each unit, record the planned and actual producer, returned artifact/check, disposition, and Chief acceptance. Explain any direct, blocked, unlaunched, or unverified work.

## Pre-final resource receipt

Tool use or worker participation, including status, requires one final `TASK RESOURCE SNAPSHOT`; `worker=0` requires confirmation, missing usage is unknown. Pure text without either needs no receipt or contract read. Follow the [per-turn resource receipt contract](resource-receipt.md). Run the read-only adapter with `--format text` as the last tool call when available.

This pre-final checkpoint excludes the final response/later telemetry; it is not terminal accounting or an invoice. Coverage is this Chief turn and direct-child turns started within it: input, cached input, output, reasoning, and total tokens per model/effort. Keep task wall time separate from overlapping per-model active elapsed time, including tools/waits. Cached input is included in input. Missing fields stay unknown; counters establish neither cost/savings nor quality/scientific validity. A host post-turn receipt may supersede it.

## Evidence and privacy

For this package's reviewed, staged release, use the [release entry](../../../README.md#staged-package-release) once with the authorized commit, push or deployment actions. It binds checks to the staged tree, reuses matching evidence and reports observed side effects. Other projects use their own native release entry. Send READY to Chief, REPAIR to the original writer and DECISION to the owner of the disputed scope or authority. Existing scientific and human review gates apply.

For an already-reviewed deployment, run [deploy-verify.py](../../../scripts/deploy-verify.py) once. Keep fixed checks and waiting inside the tool and use its [one terminal receipt](operations-and-lifecycle.md#one-terminal-receipt) for acceptance. Keep useful context and passing evidence available. Scope any live-route check to a distinct claim about actual launch behavior.

Use production evidence proportional to the claim; command success alone is not scientific validity. Keep relative paths/neutral placeholders; exclude local accounts, absolute paths, hostnames, environment/workspace/checkout/mount names, IDs, raw histories/logs without explicit human authorization. Retain compact evidence and uncertainty.

## Credits

Informed by [Agent Skills](https://agentskills.io/specification), [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents), and the [harness landscape](../../../docs/harness-landscape.md); see the [adoption ledger](../../../docs/ecosystem-and-credits.md#adoption-ledger-by-local-skill).
