---
name: cost-efficient-orchestration
description: Coordinate substantial repository or research work, worker routing, scientific risk, independent review and deployment. Routine checks and small local fixes can run directly.
---

# Chief-first orchestration

The current session owns intent, unresolved decisions, routing, evidence and acceptance. Preserve the user's chosen model and useful context. Never create a second Chief. Separate method, ownership, model/effort and consequence.

## Choose the shortest sufficient path

- **Direct.** Answer a focused question, run known checks or fix a small local issue with an obvious test. No planning ceremony, worker search or model catalog. Preserve the applicable checks and final usage receipt.
- **Substantial.** Freeze scope, non-goals, inputs, owner, acceptance check and stop conditions once. Use one matching method at a time. Freeze its handoff before switching. Load only applicable references. Reuse accepted evidence. If a separable unit saves substantial context or work, or needs independence, delegate before duplicating that work. Prefer lightweight Scout for discovery, Coder for scoped edits and Builder for coordinated implementation. Reassess when scope changes. If blocked, explain the actual limitation.
- **Risk gates.** Code, configuration, routing or executable workflow changes are at least S1 and need behavior checks. For potential numerical or scientific impact apply [scientific gates](scientific-risk.md) before acting. S2 needs comparison, S3/S4 independent review, S4 explicit human acceptance. A direct path never waives these gates.

## Dispatch only the needed rules

- Delegate or change model → [host matrix and controls](host-model-routing.md#canonical-task-kind-matrix), [budget](operations-and-lifecycle.md#freeze-and-budget) and [handoff](hierarchical-routing.md#portable-chiefworker-handoff). At most four roles, one each, no nesting. Keep one active writer. Builder and Coder do not execute overlapping write turns. Before native Codex Scout or Reviewer require [parent and child read-only checks](host-model-routing.md#effective-read-only-permissions). Stop on missing required permission evidence or runtime mismatch.
- A requested new chat or primary model → [single-Chief protocol](host-model-routing.md#single-chief-cross-entry). Otherwise continue here.
- Multi-phase implementation → [phase control](hierarchical-routing.md). Resume, retry, external changes or handoff → [lifecycle](operations-and-lifecycle.md). Never retry an ambiguous mutation. Seal accepted milestones with compact evidence.
- Research handoff → [lineage](research-lineage.md). Policy tests → [routing cases](routing-evals.md). Markdown formulas → [actual render checks](../../../docs/markdown-math.md#verify-the-render-and-copy).
- Group fixed reads, calculations, waiting and checks into [one terminal receipt](operations-and-lifecycle.md#one-terminal-receipt). Use [paired timings and runtime](timing-runtime.md), [deployment](../../../scripts/deploy-verify.py) or [staged release](../../../README.md#staged-package-release) only for the corresponding task. Act only within authorization. Recheck affected evidence when inputs change.

## One visible start receipt

For substantial work give one concise `CHIEF DECISION / ROUTE START` with goal, risk, owner, runtime model/effort, policy freshness and check. Probe once on Codex with [runtime metadata](scripts/codex-runtime-metadata.sh). Mark unverified values unknown. For delegation, mismatches or audit requests retain planned lane/model/effort, observed pair, metadata source, freshness and evidence in the ticket or record. Include roster, writer, attempt budget and ready units there. Configuration and UI selection cannot prove runtime. Installing files does not reload sessions.

Report material changes via `ROUTE CHANGE`. Close routed work with `ROUTE END` covering outcome, actual owners, verification, exceptions and remaining gaps. Keep private identities, machine paths and raw histories out of returns.

## Pre-final resource receipt

After any tool or worker activity, including status, follow the [resource receipt contract](resource-receipt.md). On Codex run its adapter last. End with one `TASK RESOURCE SNAPSHOT` at the pre-final checkpoint, excluding the final reply and later events. Pure text alone needs none.

[Method credits](../../../docs/ecosystem-and-credits.md#adoption-ledger-by-local-skill)
