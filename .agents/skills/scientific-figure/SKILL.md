---
name: scientific-figure
description: Create, revise, rebuild or audit scientific figures, tables and captions (科研绘图、论文图、图像方向、整篇图表审查). Preserve data fidelity and provenance.
---

# Scientific figure

Choose creation, revision, rebuild, single audit or suite audit. Audits inspect existing artifacts without editing. For a paper-wide comparison use [manuscript review](references/manuscript-review.md). For brain MRI apply [display checks](../scientific-data-quality/references/neuroimaging.md#display).

1. Identify the claim, accepted source values, panel roles, reading order and prohibited implications. Reuse matching source data, analysis code and editable layout. Separate analysis transformations from display changes. Resolve uncertain scientific changes before editing.
2. For complex or publication work use [figure contracts and routes](references/figure-contract-and-routes.md). Choose a renderer per panel. Rebuild from the authoritative inputs. Preserve editable geometry, safe areas and intended overlaps. An export alone cannot guarantee editability.
3. Use the [suite manifest and QA](references/suite-manifest-and-qa.md) for multiple panels, revisions, rebuilds and automated checks. Keep group definitions, anatomy, units, scales and colors consistent. Bind every meaningful label, icon, legend key or connector to its target by ID. Declare exceptions.
4. Inspect the final render at full and minimum intended sizes. Verify generated elements against accepted meaning. Trace an easily confused label, direction or scale to its source. Keep scientific and visual revisions separate.

Generate quantities from data. Preserve cohort, thresholds, uncertainty, spatial definitions, model semantics and external asset licenses. A display change that affects the comparison needs scientific review.

Return the artifact or audit, relevant source and layout pointers, transformations, checks and limits. Mark each required layer `pass`, `fail` or `unverified`. Never claim visual acceptance without a render.
