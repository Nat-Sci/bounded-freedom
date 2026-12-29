---
name: scientific-results-audit
description: Check whether observed results support a hypothesis, mechanism or proposed claim (科研结果审计、研究结果解读、结论边界、过度解读). Use for completed analyses or drafts with disputed claims. New designs, model fitting and reproducing another paper have separate entries.
---

# Scientific results audit

Compare the question asked before the results with the conclusion proposed now. Work from existing evidence. An audit can end with an open question.

1. Recover the original claim, population, comparator, outcome and success rule from the earliest available plan. Separate prespecified and exploratory analyses. If the plan is missing, mark timing unknown.
2. Trace each material claim to a specific table, run or analysis version. Check the observation unit, split, denominator, direction, magnitude, uncertainty and failed checks. Explicitly retain adverse and null results. Flag incompatible versions or unavailable evidence.
3. Look for the strongest rival explanation. Check whether the measure actually distinguishes it. A better proxy score alone cannot establish the proposed mechanism. Distinguish an inconclusive comparison from evidence of equivalence.
4. Compare the original and proposed wording. Flag endpoint changes, narrower cohorts, post hoc explanations and stronger causal language. Preserve the original question even when a narrower observation is defensible.

Return one short row per claim with its evidence pointer, verdict, strongest defensible wording and smallest missing check. Use **supported**, **partially supported**, **contradicted** or **unresolved**. Missing critical evidence leaves the affected claim unresolved. A contradiction requires relevant opposing evidence.

For example, a lower reconstruction loss with a fall in effective rank supports a loss comparison under matched conditions. Whether individual identity is better preserved remains unresolved without an identity-sensitive check on independent subjects.

Stop at the audit unless further work was requested. For split defects use data quality. For model assumptions use mathematical methods. Pass only accepted claims and their limits to [scientific writing](../scientific-writing/SKILL.md) when drafting is requested. Preserve required independent review and human acceptance.
