---
name: cost-efficient-orchestration
description: Coordinate substantial repository or research work, worker routing, scientific risk, independent review and deployment. Routine checks and small local fixes can run directly.
---

# Chief-first orchestration

The current session owns intent, unresolved decisions, routing, evidence and acceptance. Preserve the user's chosen model and useful context. Never create a second Chief. Separate method, ownership, model/effort and consequence.

## Choose the shortest sufficient path

- **Direct.** Answer a focused question, run known checks or fix a small local issue with an obvious test. No planning ceremony, worker search or model catalog. Preserve the applicable checks and final usage receipt.
- **Substantial.** Freeze the goal, limits, owner, inputs and acceptance check. Name a plausible false success and the smallest test that could expose it. Reuse sound evidence. Delegate before duplicating separable work when it saves effort or needs independence. Scout discovers, Coder edits, Builder integrates. Close one method before switching.
- **Risk gates.** Code, configuration, routing and executable changes require at least S1 behavior checks. Apply [scientific gates](scientific-risk.md) first. S2 adds a comparison, S3/S4 independent review, S4 human acceptance. No shortcut waives these gates.

## Dispatch only the needed rules

- Delegate or change model → [host matrix and controls](host-model-routing.md#canonical-task-kind-matrix), [budget](operations-and-lifecycle.md#freeze-and-budget) and [handoff](hierarchical-routing.md#portable-chiefworker-handoff). At most four roles, one each, no nesting. Keep one active writer. Builder and Coder do not execute overlapping write turns. Before native Codex Scout or Reviewer require [parent and child read-only checks](host-model-routing.md#effective-read-only-permissions). Stop on missing required permission evidence or runtime mismatch.
- New chat or primary model → [single-Chief protocol](host-model-routing.md#single-chief-cross-entry). Otherwise continue here.
- Multi-phase implementation → [phase control](hierarchical-routing.md). Resume, retry, external changes or handoff → [lifecycle](operations-and-lifecycle.md). Never retry an ambiguous mutation. Seal accepted milestones with compact evidence.
- Research → [lineage](research-lineage.md). Review or outcome comparison → [quality checks](quality.md). Policy tests → [routing cases](routing-evals.md). Markdown math → [verify rendering](../../../docs/markdown-math.md#verify-the-render-and-copy).
- Group fixed reads, calculations, waiting and checks into [one terminal receipt](operations-and-lifecycle.md#one-terminal-receipt). Use [paired timings and runtime](timing-runtime.md), [deployment](../../../scripts/deploy-verify.py) or [staged release](../../../README.md#staged-package-release) only for the corresponding task. Act only within authorization. Recheck affected evidence when inputs change.

## One visible start receipt

For substantial work give one concise `CHIEF DECISION / ROUTE START` with goal, risk, owner, runtime model/effort, policy freshness and check. Probe once on Codex with [runtime metadata](scripts/codex-runtime-metadata.sh). Mark unverified values unknown. For delegation, mismatches or audit requests retain planned lane/model/effort, observed pair, metadata source, freshness and evidence in the ticket or record. Include roster, writer, attempt budget and ready units there. Configuration and UI selection cannot prove runtime. Installing files does not reload sessions.

Report material changes via `ROUTE CHANGE`. Close routed work with `ROUTE END` covering actual owners, decision, evidence and gaps. Distinguish tests passing from acceptance. Keep local identities, paths and raw histories private.

## Pre-final resource receipt

After any tool or worker activity, including status, follow the [resource receipt contract](resource-receipt.md). On Codex run its adapter last. End with one `TASK RESOURCE SNAPSHOT` at the pre-final checkpoint, excluding the final reply and later events. Pure text alone needs none.

[Method credits](../../../docs/ecosystem-and-credits.md#adoption-ledger-by-local-skill)
