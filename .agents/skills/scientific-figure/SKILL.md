---
name: scientific-figure
description: Create, revise or audit scientific figures and review manuscript figures, tables and captions for fidelity, provenance and orientation (科研绘图、论文图、图像方向、整篇图表审查). Distinguish visual communication from generating scientific evidence.
---

# Scientific figure

A scientific figure is a visual argument. Freeze what the figure must communicate before choosing how to draw it.

## Select the entry

Choose one operation before changing an artifact:

- **Create:** design and build a new figure.
- **Revise:** change an existing figure within a declared scientific or visual scope.
- **Rebuild:** regenerate from the retained data/code and layout authorities rather than patching a rendered output.
- **Audit:** inspect one figure without changing it unless the user separately authorizes repair.
- **Suite audit:** inspect shared figure semantics. For a whole paper, use [manuscript review](references/manuscript-review.md) to compare figures, tables and captions with the abstract.

For brain MRI panels, apply the shared [display checks](../scientific-data-quality/references/neuroimaging.md#display). For an audit alone, inspect existing artifacts and report findings without rebuilding them.

## Work in two stages

### 1. Design

Freeze the visual claim, evidence and lineage, panel roles, reading order, analysis and display transformations, shared semantics, layout grid, safe area, object anchors, allowed overlaps, prohibited implications, and acceptance checks. Use a manifest for a multi-panel figure or figure suite. A design remains `draft` until these decisions are explicit; only `frozen` designs proceed to a consequential build.

Read [figure contract and build routes](references/figure-contract-and-routes.md) before designing a multi-panel, architecture, neuroimaging, electrophysiology, or publication-ready figure.

### 2. Build and verify

Route each panel from its scientific source and representation need. Prefer TikZ or PGFPlots for structured geometry, formulas, precise annotations, or suitable LaTeX-native plots. Use code-first SVG/PDF for quantitative plots, established domain tools for measured images and maps, and SVG/Draw.io or PPTX when irregular or collaborative vector editing is the limiting factor. PDF is a delivery container, not an editable authority, and neither PDF nor PPTX guarantees that every object is vector.

Preserve two authorities when they differ: data and analysis code own values and data geometry; the editable layout source owns panel placement, typography, annotations, and assembly. A layout tool must not silently alter code-derived content.

Read [suite manifest and QA](references/suite-manifest-and-qa.md) when tracking panels, revisions, rebuilds, shared Figure 1-N semantics, or machine checks.

For retained findings, link only the records used in this figure.

## Required controls

1. Route and record each panel independently; do not force a whole figure through one renderer.
2. Keep analysis transformations separate from display-only transformations.
3. Record the data/code authority and editable layout authority.
4. Track scientific and visual changes separately; uncertainty is treated as scientific until resolved.
5. Give Figure 1-N a shared semantic contract for terms, colors, groups, units, scales, anatomy, and stated exceptions.
6. End each required QA layer with `pass`, `fail`, or `unverified`. Visual QA must inspect the final render at full and smallest intended viewing size; missing evidence is never a pass.
7. Bind every non-decorative label, icon, legend key, and connector to a stable semantic object ID. One label has one target by default; shared labels, multi-target connectors, and intentionally unlabeled objects require an explicit exception. Proximity, numbering, or visual similarity alone is not a binding.

Use tools for manifest, file and render checks. Verify generated visual elements against the accepted meaning.

For a consequential panel, trace one easily swapped label, direction or scale back to source values and verify it in the final render.

## Required return

For focused questions give findings, evidence and limits. For a full handoff include

- selected entry and frozen or unresolved design contract;
- panel manifest, selected route, editable source, and rendered artifact;
- semantic object and label/icon/connector bindings when the figure contains diagrams, legends, callouts, or routed elements;
- data/code and layout authorities, transformations, external assets, and lineage links;
- scientific and visual change records when revising or rebuilding;
- machine, visual, and scientific QA results as `pass`, `fail`, or `unverified`;
- caption inputs, known limitations, and required human or independent review.

## Boundaries

- Attractive output is not evidence that the visual encoding or interpretation is correct.
- Do not manually place values that should be generated from data.
- Do not silently change cohorts, exclusions, aggregation, thresholds, coordinate space, hemispheres, atlases, interpolation, labels, or uncertainty to improve appearance.
- A display transformation that changes the visible scientific comparison is a scientific change.
- Preserve the license and attribution of external icons, templates, fonts, and anatomical assets.
- Treat image-model-generated labels, icons, arrows, and topology as `unverified` until their declared bindings and meanings are checked against the frozen design.
- A figure visualizes evidence or a finding; it is not additional independent evidence.
- Consume accepted equations, model properties, and loss definitions from the
  relevant mathematical Skill. Figure work may visualize or typeset them, but
  it must not silently repair, simplify, or invent their scientific meaning.

[Method credits](../../../docs/ecosystem-and-credits.md#adoption-ledger-by-local-skill)
