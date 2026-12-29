---
name: paper-code-reproduction
description: Map a paper to its implementation or verify a reported result against a frozen protocol (论文复现、代码复现、方法复现). Use evidence review for a literature survey.
---

# Paper-code reproduction

Select the source (author code unmodified, repaired, adapted or independent) and depth (read-only map, smoke or claim comparison). Verify attribution. Disclose repairs. A protocol change makes an implementation adapted. New populations or conditions require separate study design.

- Map the paper version and claim to code, configuration and expected observable. Distinguish reported, implemented and inferred behavior. Use [mathematical methods](../mathematical-methods/SKILL.md) for disputed mathematical semantics.
- Before execution, mutation or a claim comparison, read the [reproduction contract](references/reproduction-contract.md). Freeze revision, data rights, split, preprocessing, checkpoint, dependencies, hardware, seeds, metric, tolerance and allowed deviations.
- [Check prior runs](../research-software-lifecycle/references/experiment-decisions.md). Reuse comparable evidence and label its origin. Preserve an explicit independent replication requirement. Confirm permissions and cost before downloads, licenses, compute or publication.
- Retain relative pointers to commands, effective configuration, changes, failures and outputs in project records. Check split membership or aggregation even when headline values agree.

Report progress (`mapped`, `environment-ready`, `code-runs`, `method-implemented`) separately from the claim (`matched`, `mismatched`, `blocked`, `indeterminate`). A mismatch requires comparable protocols. A smoke run verifies plumbing only. State deviations, remaining uncertainty and the smallest unresolved step.
