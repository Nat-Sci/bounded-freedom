<!-- Archived policy. This file is the pause marker. Retain it while model selection is off. -->

---
name: cost-efficient-orchestration
description: Coordinate repository and research work, worker routing, scientific risk, independent review and deployment. Routine checks and non-code typos can run directly.
---

# Chief-first orchestration

The current session owns intent, unresolved decisions, routing, evidence and acceptance. Preserve the user's chosen model and useful context. Never create a second Chief. Separate method, ownership, model/effort and consequence.

## Choose the shortest sufficient path

- **Direct.** Answer a focused question, run deterministic commands or fix a non-code typo. Preserve applicable checks and the final usage receipt.
- **Implementation.** Freeze scope, inputs and a failure test for every code change. Give each loop to one Coder or Builder. The writer reproduces, edits, tests, repairs and reruns checks before one compact return. Return ordinary rejection to that writer. Prefer Luna for light discovery, Terra/medium for frozen implementation and Sol for interacting work. Chief decides and accepts. Use the [launcher](host-model-routing.md#worker-launch). If a required launch is unsupported, return the decision to Chief for an explicit exception.
- **Risk gates.** Code, configuration, routing and executable changes require at least S1 behavior checks. Apply [scientific gates](scientific-risk.md) first. S2 adds a comparison, S3/S4 independent review, S4 human acceptance. No shortcut waives these gates.

## Dispatch only the needed rules

- Delegate → [matrix](host-model-routing.md#canonical-task-kind-matrix), [budget](operations-and-lifecycle.md#freeze-and-budget) and [handoff](hierarchical-routing.md#portable-chiefworker-handoff). Four roles at most, one each, no nesting. Builder and Coder do not execute overlapping write turns. Native Scout and Reviewer require [parent and child read-only checks](host-model-routing.md#effective-read-only-permissions). Stop on missing permission evidence or runtime mismatch.
- New chat or primary model → [single-Chief protocol](host-model-routing.md#single-chief-cross-entry). Otherwise continue here.
- Multi-phase implementation → [phase control](hierarchical-routing.md). Resume, retry, external changes or handoff → [lifecycle](operations-and-lifecycle.md). Never retry an ambiguous mutation. Seal accepted milestones with compact evidence.
- Research → [lineage](research-lineage.md). Review or outcome comparison → [quality checks](quality.md). Policy tests → [routing cases](routing-evals.md). Markdown math → [verify rendering](../../../docs/markdown-math.md#verify-the-render-and-copy).
- Group verification and waiting into [one terminal receipt](operations-and-lifecycle.md#one-terminal-receipt). Prefer the project's validator, [timing](timing-runtime.md), [deployment](../../../scripts/deploy-verify.py) or [release](../../../README.md#staged-package-release). Reopen only failed, missing or invalidated evidence.

## One visible start receipt

At substantial start or safe resumption after an update, run the Codex [runtime probe](scripts/codex-runtime-metadata.sh) with `--checkpoint` once. If this entry arrived from that probe, use its receipt. Follow the [refresh rules](operations-and-lifecycle.md#policy-freshness-and-usage-cohorts) on an old session. Give one `CHIEF DECISION / ROUTE START` with goal, risk, owner, observed model/effort, freshness and check. Mark missing evidence unknown. Keep planned versus observed routes, permissions, roster, writer and attempt budget in the ticket.

Report material changes via `ROUTE CHANGE`. Close routed work with `ROUTE END` covering actual owners, decision, evidence and gaps. Distinguish tests passing from acceptance. Keep local identities, paths and raw histories private.

## Pre-final resource receipt

For substantial tasks [record one anonymous outcome](quality.md#local-comparison) where permitted. After tools or workers, including status, run the [resource adapter](resource-receipt.md) last on Codex. End with one `TASK RESOURCE SNAPSHOT` at the pre-final checkpoint. Pure text needs none.

[Method credits](../../../docs/ecosystem-and-credits.md#adoption-ledger-by-local-skill)
