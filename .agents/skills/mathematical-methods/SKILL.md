---
name: mathematical-methods
description: Map claims, equations, code and data, then analyze statistical models, neural-network properties, losses or optimization (数学建模、统计分析、纵向与横断面分析、临床预测验证、网络数学、损失函数、优化). Exclude routine typesetting and machine-checked proofs.
---

# Mathematical methods

Recover the mathematical problem defined by existing artifacts, then apply one bounded mathematical method. Keep source statements, executable behavior, analyst derivation, and proposed changes distinguishable.

Use this single entry. For imaging statistics, consult [neuroimaging analysis checks](../scientific-data-quality/references/neuroimaging.md#analysis) only when acquisition, site or spatial assumptions affect the answer.

## Start with the problem map

Read [the problem-mapping contract](references/problem-map.md) when the mathematical objects, assumptions, or paper-code-data correspondence have not already been accepted. It recovers:

- variables, domains, shapes, units, indices, functions, distributions, objectives, and constraints;
- the chain `claim -> mathematical statement -> code path -> data fields -> output`;
- implicit assumptions, approximations, identifiability, well-posedness, inconsistencies, and unknowns;
- one bounded method recommendation or a stop condition.

An accepted and versioned problem map may be reused. Do not remap an unchanged source boundary merely to invoke a module.

## Select one method module

Stop after the problem map if it answers the user's question. Otherwise, after the map is accepted, read at most one primary module for the current work unit:

| Bounded question | On-demand module |
| --- | --- |
| Which statistical model answers a frozen cross-sectional, longitudinal, developmental, normative, diagnostic, or prognostic question? | [Statistical model analysis](references/statistical-model-analysis/method.md) |
| What does a neural network compute, and what can be established about its information paths, invariance, identifiability, stability, or optimization dynamics? | [Neural-network mathematical analysis](references/neural-network-mathematical-analysis/method.md) |
| What objective is actually optimized, where do its gradients flow, and are its reductions, weights, constraints, and surrogate aligned with the target? | [Loss, objective, and optimization analysis](references/loss-objective-optimization/method.md) |

An optional next-module recommendation does not authorize executing it. If a further question remains and none matches, return to project authority or another discoverable Skill. If strict or machine-checked proof is required, record `formal-proof-gap`; `formal-proof-verification` remains Future Work.

Switch modules only after accepting a checkpoint with the source map, definitions, findings, open question, next check and stop condition.

For retained inputs or results, carry only the relevant source and claim links.

For a disputed mechanism, identify a rival mathematical explanation. Specify one counterexample or minimal comparison, the predictions under both explanations and what remains unidentified.

## Required return

For focused questions give findings, evidence and limits. For a full handoff include

- selected stage and, when applicable, one primary method module;
- frozen source, version, question or claim, permitted inference, and evidence boundary;
- mathematical objects, assumptions, correspondence, and evidence states required by the problem map;
- module-specific contract, checks, supported conclusion, prohibited conclusions, and remaining uncertainty;
- one bounded next owner, verification target, handoff, and stop condition;
- every theorem-like obligation and explicit `formal-proof-gap` status when strict proof is required.

## Boundaries

- Start from supplied or discoverable artifacts. Do not silently replace an author's model, invent unsupported mathematics, or redefine a clinical or scientific target.
- Keep `reported`, `observed`, `derived`, `inferred`, `proposed`, `contradicted`, and `unknown` evidence states distinct.
- `paper-code-reproduction` owns source identity, execution protocol, and claim comparison. This Skill owns the mathematical semantics inside that boundary.
- `scientific-data-quality` owns schema, exclusions, transformation provenance, split integrity, and leakage. Passing QC does not validate a statistical or mathematical claim.
- Algebra, symbolic manipulation, automatic differentiation, diagnostics, numerical probes, unit tests, and absence of a counterexample do not certify a universal theorem.
- Analysis does not authorize unrestricted implementation, training, clinical thresholds, individual diagnosis, treatment, or deployment.

[Method credits](../../../docs/ecosystem-and-credits.md#adoption-ledger-by-local-skill)
