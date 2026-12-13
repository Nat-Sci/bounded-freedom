---
name: evidence-review
description: Find, screen and synthesize research literature for a rapid scan, systematic review, evidence map or bounded novelty check. Use study design for new hypotheses.
---

# Evidence review

Produce a review whose conclusion is no broader than its search and evidence.

## Choose the review mode

- **Rapid scan:** orient the user, find vocabulary and representative work, and expose obvious uncertainty. Never imply completeness.
- **Bounded evidence map:** default for a practical research question. Search a frozen boundary, compare included studies, and report likely omissions.
- **Systematic or novelty review:** use only when the user needs protocol-level screening, a defensible novelty claim, or a consequential evidence base.

Read [references/modes-and-schema.md](references/modes-and-schema.md) before systematic, novelty, or large-corpus work. It defines required artifacts, evidence fields, and stop conditions.

Read [references/search-and-citation.md](references/search-and-citation.md) when using seed papers, citation searching, a domain-specific search profile, or search repair. It defines how those methods are calibrated, logged, repaired, and stopped.

Read the shared [research-lineage contract](../cost-efficient-orchestration/research-lineage.md) when the review will feed hypothesis design, reproduction, writing, figures, software, or a durable project knowledge network. Use stable source, evidence, and claim IDs without requiring a graph database.


## Freeze before searching

Record:

- the exact question and key concepts;
- population, method, outcome, domain, or other relevant eligibility dimensions;
- the domain profile and role of any seed set;
- sources, date range, language, publication types, and exclusions;
- the intended mode and stopping rule;
- what the review may and may not conclude.

If the boundary is supplied by the user, preserve it. If it is inferred, label it.

## Workflow

1. Build a domain profile and expand concepts into auditable search terms, including important aliases and exclusions.
2. Calibrate with a labeled seed set when useful, then freeze versioned, source-specific queries.
3. Keep an exact search log: source, query version, filters, date searched, and hit count when available.
4. Run declared backward or forward citation searches when they can materially improve coverage; keep their provenance separate from database results.
5. Separate records that were discovered, deduplicated, screened, retrieved, and included.
6. Repair a search only after recording the diagnostic failure and the smallest justified change.
7. Read to the depth needed for the mode. Do not treat titles, abstracts, snippets, or generated summaries as full-text evidence.
8. Extract cited evidence into stable fields rather than prose memory. When lineage is needed, keep source, evidence, reported claim, and reviewer synthesis as separate records with typed links.
9. Compare methods, samples, assumptions, results, limitations, and contradictory evidence.
10. Record bounded gaps only after checking whether they reflect missing retrieval, inaccessible evidence, inconsistent findings, weak measurement, an untested mechanism, or limited transfer to the target population or setting.
11. State the supported conclusion, its boundary, confidence, unresolved conflicts, and remaining retrieval risk.

## Required return

For a focused question, return the relevant finding, evidence and limits. For a full handoff include the following.

- review mode and frozen boundary;
- search log and corpus counts appropriate to that mode;
- seed, citation-search, and repair ledgers when those methods affected the corpus;
- evidence table with source locations;
- stable source, evidence, claim, and gap IDs with typed relationships when another research stage will consume the review;
- agreements, conflicts, and plausible reasons for disagreement;
- conclusion with calibrated language;
- missing evidence, likely blind spots, and next search only if it could change the decision.

## Evidence boundaries

- Citation existence is not evidence that the cited passage supports the claim; verify the source location.
- A seed paper calibrates discovery; it is not automatically included evidence and does not prove recall.
- Citation searching supplements a text or database search when completeness matters; citation links are not eligibility decisions.
- Search volume, citation count, and majority vote do not establish truth.
- A database or paper-QA tool can retrieve from a corpus but cannot establish that the corpus is complete.
- Novelty is always bounded by the searched sources, dates, languages, terminology, and accessible full text.
- A knowledge network is a view of retained evidence relationships; network position, node count, or link density is not scientific evidence.
- When a retained source or claim needs equation, implementation, or data-object
  reconstruction, hand the bounded anchors to
  [`mathematical-methods`](../mathematical-methods/SKILL.md) for the
  problem-mapping stage.
  Evidence review still owns corpus boundaries and source support; the
  mathematical Skill does not reopen the search by itself.

[Routing](../cost-efficient-orchestration/SKILL.md) · [Usage after tools or workers](../cost-efficient-orchestration/resource-receipt.md) · [Method credits](../../../docs/ecosystem-and-credits.md#adoption-ledger-by-local-skill)
