---
name: paper-code-reproduction
description: Trace a published claim to its implementation, select a reproduction target and test protocol fidelity or agreement with the reported result.
---

# Paper-code reproduction

Trace a claim from paper text to executable behavior and report the strongest status actually demonstrated.

## Choose two axes

Select implementation source and evidence depth separately.

**Implementation source**

- **Author code, unmodified:** use an author-associated repository and pinned commit without behavioral edits.
- **Author code, repaired:** preserve the intended method while making disclosed environment, compatibility, or defect corrections.
- **Adapted implementation:** reuse code while changing a protocol or method surface; do not present it as the original implementation.
- **Independent implementation:** implement from the paper contract without reusing author code for the core behavior.

**Evidence depth**

- **Map:** connect concepts, equations, claims, and experimental settings to files, functions, configs, data, and outputs. Read-only by default.
- **Smoke:** establish the environment and run the smallest representative path to expose missing dependencies, data, checkpoints, or configuration.
- **Claim:** compare a named metric, table, figure, or other observable against a frozen protocol and tolerance.

For example, `author code, repaired + smoke` and `independent implementation + claim` are different routes and support different conclusions. New-data, new-population, or new-condition replication belongs in study design and project execution rather than silently becoming a fourth source route.

Read [references/reproduction-contract.md](references/reproduction-contract.md) before mutation, execution, or a claim-level result.

Read the shared [research-lineage contract](../cost-efficient-orchestration/research-lineage.md) when the target comes from an evidence map or hypothesis record, or when the result will feed a finding, figure, manuscript, or software artifact. Preserve incoming claim, hypothesis, prediction, and study IDs rather than recreating them.


## Freeze the target

Record the paper version, candidate and selected repositories, source evidence, commit, implementation source, evidence depth, target claim, expected observable, data and license boundary, environment, hardware assumptions, seeds, metric definition, and permitted deviations. If any identity is unknown, keep the result provisional.

## Workflow

1. Select the implementation source and evidence depth, preserving any incoming lineage IDs.
2. Confirm why the selected repository is author-associated or record it as an external reference; do not infer identity from a similar name alone.
3. Turn each target claim into explicit implementation requirements. Keep paper statements, code behavior, external reference evidence, and reviewer inference separate.
4. Bind environment, data, checkpoint, preprocessing, split, metric, and evaluation identities before a run.
5. Check data, permission, compute, time, and expected decision value before climbing the cost ladder.
6. Preserve commands, effective configs, changes, logs, outputs, and failures needed to audit the status. Classify every repair by its effect on implementation identity.
7. Compare against the paper or baseline using predeclared tolerances and explain deviations.
8. Report progress and claim comparison separately rather than collapsing them into one success label.
9. When the run informs later research, create an identified run and finding receipt linked to the tested claim, hypothesis, prediction, or study; do not silently update those upstream records.

## Status vocabulary

**Progress:** `mapped`, `environment-ready`, `code-runs`, `method-implemented`.

**Claim comparison:** `matched`, `mismatched`, `blocked`, `indeterminate`.

Progress does not imply a claim result. `mismatched` requires a sufficiently matched protocol; missing data or an unresolved identity is `blocked` or `indeterminate`, not evidence that the paper is false.

## Required return

For a focused question, return the relevant finding, evidence and limits. For a full handoff include the following.

- frozen target, implementation source, and evidence depth;
- claim-to-code map with exact source locations;
- implementation requirements, reference evidence, and unresolved assumptions;
- environment, data, config, checkpoint, and metric identities;
- resource decision and classified change record when execution or repair occurs;
- executed commands and observable outputs, or a read-only mapping receipt;
- comparison against expected behavior;
- progress, claim comparison, deviations, blockers, and next smallest decisive test;
- run, finding, and artifact relationships when the result enters the project research lineage.

## Boundaries

- Do not download restricted data, accept licenses, spend substantial compute, or publish results without the required authority.
- A smoke run validates plumbing, not numerical or scientific agreement.
- A repair that changes protocol or method moves the route to `adapted`; it cannot silently retain author-code identity.
- Independent implementation may test a paper specification but cannot inherit the author's implementation identity.
- This Skill owns the paper, implementation source, protocol, run, and claim
  comparison. Hand exact paper/code/data anchors to
  [`mathematical-methods`](../mathematical-methods/SKILL.md) when the
  mathematical semantics or a code-equation mismatch must be reconstructed;
  return the accepted map before changing the reproduction protocol.
- A failed reproduction does not by itself refute the paper; distinguish mismatch, missing information, environment failure, and genuine contradictory evidence.
- Do not tune toward reported values or silently downscale a retained claim. Change the target explicitly or report it as blocked.
- A reproduction finding may update confidence in a bounded claim, but successful execution or software tests do not create new scientific evidence by themselves.

[Routing](../cost-efficient-orchestration/SKILL.md) · [Usage after tools or workers](../cost-efficient-orchestration/resource-receipt.md) · [Method credits](../../../docs/ecosystem-and-credits.md#adoption-ledger-by-local-skill)
