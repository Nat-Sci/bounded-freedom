# Ecosystem, influences, and credits

> Model selection and worker scheduling are archived. See [active research methods](skill-coordination.md) for the current behavior.

BoundedFreedom did not begin from a blank page. Research methods, agent Skills, scientific tools, benchmarks, and coding harnesses already solve important parts of the problem. This page explains what those projects do, what BoundedFreedom learns from them, and where the boundary remains.

A link here means **influence or interoperability**, not bundled code, endorsement, or automatic trust. The Skills are an original synthesis. Third-party repositories are not vendored or installed by default.

## What the repository owns

| Area | Question | Current BoundedFreedom boundary |
| --- | --- | --- |
| Control plane | Who owns the decision? | User and host settings govern models. Project permissions and independent review still apply. |
| Method plane | Which method fits the requested result? | Nine research Skills with specialized references loaded on demand. |
| Capability plane | Which database, library, runtime, or external service performs the work? | Selected per project; not bundled into Chief or installed by default |
| Evaluation plane | How are quality, cost, reproduction, and failure types measured? | Route receipts define accepted outcomes, rework, escalation, time, and evidence coverage; authoritative cost calibration is still needed |
| Project plane | Which data, cohort, split, atlas, compute, ethics, and acceptance rules apply? | Owned by the working project's instruction and task files |

This repository is deliberately strongest in the first two layers. It should route good external capabilities and project rules, not compete with broad Skill catalogs or rebuild every scientific tool.

The optional Codex proxy adapter was prompted by Goat Yang's [reconnecting diagnosis](https://goatyang.com/ai-practice/agents/chatgpt-codex/codex-reconnecting.html). BoundedFreedom adopts only the smallest verified idea: when HTTPS is reachable, WebSocket times out, and an active macOS proxy is not inherited, explicitly import that system proxy into a local managed `.env` block. The repository does not copy an endpoint, enable TUN mode, or select an HTTP-only provider by default; current OpenAI configuration documentation and local diagnostics remain the authority for compatibility.

## The related-work map

### Research methods and Skill collections

| Project | What it contributes | How BoundedFreedom uses the idea |
| --- | --- | --- |
| [scientific-research-skills](https://github.com/jxtse/scientific-research-skills) | Practical search and progressive paper-reading methods | Supports the distinction between a quick orientation and a deeper evidence review; adapters are not loaded by default |
| [systematic literature review Skill](https://github.com/yananlong/codex-skills/blob/main/research/research-systematic-literature-review/SKILL.md) | Review modes, corpus freeze, search records, evidence tables, and assurance checks | Informs `evidence-review`; BoundedFreedom keeps a lighter bounded evidence map as the normal mode |
| [research-paper-code-study](https://github.com/baizhanxu/research-paper-code-study-codex-skill) | Mapping a paper concept to files, classes, functions, and configuration | Informs the understanding mode of `paper-code-reproduction`; runnable code is still not treated as reproduced evidence |
| [scientific-agents](https://github.com/K-Dense-AI/scientific-agents) | Profession-specific context, including research software engineering | Used selectively at project or specialist scope; it does not replace Chief with a permanent persona |
| [Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills) | A broad catalog of research Skills and scientific data routes | A source to inspect selectively, not a catalog to install or load wholesale |
| [BioSkills](https://github.com/nggsam/bioskills) | A biology-focused path from hypothesis and literature through analysis, validation, review, and reporting | Useful method and validation reference; its domain workflow and subagent structure are not the general Chief default |
| [sci-using-kit](https://github.com/keithhegit/sci-using-kit) | Evidence-bounded manuscript planning, claim support, reviewer preflight, and submission workflow | Informs the evidence boundary for scientific writing |

### Mathematical methods and optional runtimes

| Source | What it contributes | Boundary in BoundedFreedom |
| --- | --- | --- |
| [Stan User's Guide](https://mc-stan.org/docs/stan-users-guide/index.html) | Statistical model construction, dependence, missingness, diagnostics, and generated-quantity patterns | Informs the `mathematical-methods` statistical module; Stan is an optional project runtime, not the method itself |
| [WHO Child Growth Standards](https://www.who.int/tools/child-growth-standards/standards) and [lifespan normative modeling guidance](https://elifesciences.org/articles/85082) | Age-conditioned reference distributions, developmental trajectories, centiles, and individual deviation | Inform the developmental/normative profile; cohort, instrument, reference population, and clinical meaning remain project-owned |
| [TRIPOD+AI](https://www.bmj.com/content/385/bmj-2023-078378), [PROBAST+AI](https://www.bmj.com/content/388/bmj-2024-082505), and [STARD-AI](https://www.nature.com/articles/s41591-025-03953-8) | Reporting, bias, applicability, and diagnostic-accuracy boundaries for prediction and AI studies | Inform the clinical-prediction profile; they do not authorize patient-level diagnosis or deployment |
| [PyTorch automatic differentiation notes](https://docs.pytorch.org/docs/stable/notes/autograd.html) | Executable gradient semantics, non-differentiable behavior, and autograd inspection | Optional evidence for network and loss audits; observed gradients are not a universal proof |
| [Theorem Proving in Lean 4](https://docs.lean-lang.org/theorem_proving_in_lean4/) | A future route for machine-checked definitions, statements, and proofs | Reference for `formal-proof-verification` Future Work only; no proof assistant or certification layer is currently bundled |

### Research systems, tools, and evaluation

| Project | Main role | Boundary in BoundedFreedom |
| --- | --- | --- |
| [codex-PaperFactory](https://github.com/happystander/codex-PaperFactory) | Persistent end-to-end research state and recovery | Advanced system reference; too much machinery for the default path |
| [PaperQA2](https://github.com/Future-House/paper-qa) | Cited question answering over an available paper corpus | Optional retrieval tool; cannot establish that the corpus is complete |
| [ASReview](https://github.com/asreview/asreview) | Active-learning support for large screening sets | Optional screening tool; human decisions and protocol evidence remain necessary |
| [SciAtlas](https://github.com/zjunlp/SciAtlas) | Executable paper search, review, and idea workflows with quick and deeper modes | Useful adapter and artifact pattern; its services and runtime are not required by the portable method |
| [SciAgent](https://github.com/smestern/sciagent) | A scientific-analysis runtime with planning, data quality, code scanning, bounds checking, and validation | Useful execution and guardrail ideas; BoundedFreedom does not adopt its fixed crew or full runtime by default |
| [Paper2Code](https://github.com/going-doer/Paper2Code) and [DeepCode](https://github.com/HKUDS/DeepCode) | Building code from papers and other technical sources | Builder references; generated code is not evidence that a scientific claim was reproduced |
| [paperReproductAgent](https://github.com/Winter-And-You-Gone/paperReproductAgent) | Finding likely author repositories and running staged first-pass checks with explicit fallback | Informs source discovery, runnable checks, and downgrade records; its runtime and task-family adapters are not bundled |
| [ReproAgent](https://arxiv.org/abs/2608.24291) | A persistent paper-to-code contract with separate implementation requirements and reference evidence | Informs the distinction between paper obligations, external implementation clues, and unresolved assumptions; its multi-stage runtime is not adopted |
| [Veritas](https://github.com/ChicagoHAI/veritas) | Claim-level reproduction with execution separated from evidence grading | Supports explicit per-claim evidence and an independent grader; its runtime is not bundled |
| [PaperBench](https://github.com/openai/frontier-evals/tree/main/project/paperbench), [AutoExperiment](https://github.com/j1mk1m/AutoExperiment), [SciReplicate-Bench](https://github.com/xyzCS/SciReplicate-Bench), [SocSci-Repro-Bench](https://github.com/malizad/SocSci-Repro-Bench), [ScienceAgentBench](https://github.com/OSU-NLP-Group/ScienceAgentBench), and [CORE-Bench](https://github.com/siegelz/core-bench) | Evaluation of author-code replay, partial or independent implementation, and scientific coding across different domains | Support separate code-source and evidence-depth decisions, explicit failure states, cost measurement, controlled tasks, and independent grading; benchmarks are evaluation inputs, not everyday workflows |
| [AI Scientist](https://github.com/SakanaAI/AI-Scientist) and [open-coscientist](https://github.com/jataware/open-coscientist) | End-to-end autonomous research systems | Architecture references, not the cost-efficient default execution model |

CORE-Bench now directs users to the Holistic Agent Leaderboard because its original harness is no longer actively maintained. It remains useful as a benchmark and dataset reference, not as a runtime dependency.

### Scientific figures and domain tools

| Route | Useful projects | Boundary in BoundedFreedom |
| --- | --- | --- |
| Claim-first editable design | [Scientific Figure Design](https://github.com/qhy991/Scientific-Figure-Design), [Academic Figure](https://github.com/HututuWorks/academic-figure) | Design the evidence and panel roles before selecting a renderer; style examples remain optional priors |
| Editable AI/CV diagrams | [PlotNeuralNet](https://github.com/HarisIqbal88/PlotNeuralNet), [NN-SVG](https://github.com/alexlenail/NN-SVG) | Prefer editable vector output and verify labels and topology |
| Method illustrations | [PaperVizAgent](https://github.com/google-research/papervizagent), [AutoFigure-Edit](https://github.com/ResearAI/AutoFigure-Edit), [LiveFigure](https://github.com/tsinghua-fib-lab/LiveFigure) | Drafting routes only; a figure contract and visual review still control the claim |
| Rebuild and figure-suite control | [FigRecipe](https://github.com/scitex-ai/figrecipe), [scientific-figure-skills](https://github.com/adjurtime/scientific-figure-skills) | Keep reproducible data/code separate from editable layout, route per panel, and audit Figure 1-N; these runtimes are optional rather than bundled |
| Neuroimaging and neuroscience | [Nilearn](https://github.com/nilearn/nilearn), [MNE-Python](https://github.com/mne-tools/mne-python), [BrainSpace](https://github.com/MICA-MNI/BrainSpace), [neuromaps](https://github.com/netneurolab/neuromaps), [netplotbrain](https://github.com/wiheto/netplotbrain), [ggseg](https://github.com/ggsegverse/ggseg) | Established execution libraries; projects must still bind space, atlas, orientation, threshold, and provenance |
| Psychology and behavioral science | [ggdist](https://github.com/mjskay/ggdist), [raincloudplots](https://github.com/jorvlan/raincloudplots), [see](https://github.com/easystats/see) | Code-first result figures from real data, not image-model reconstruction |

### Research software practice

| Source | What it contributes | Boundary in BoundedFreedom |
| --- | --- | --- |
| [rrtools](https://github.com/benmarwick/rrtools) | A research compendium that keeps research code, writing, environment, and outputs together | Informs the durable-container concept; its R package layout is not mandatory |
| [Copier](https://github.com/copier-org/copier) and [Cruft](https://github.com/cruft/cruft) | Traceable scaffold identity, drift checks, diffs, and downstream updates | Informs reviewed frame migration; upstream changes are never accepted automatically |
| [research-lab-notebook](https://github.com/osteele/research-notebook) | Durable Agent-facing state for plans, experiments, findings, and publication claims | Informs a small persistent baseline; its full file set is not required |
| [UW-SSEC Savvy](https://github.com/uw-ssec/savvy) | Bounded planning, implementation, experiments, validation, and handoff | Informs the capability-increment loop without adding a second dispatcher or standing team |
| [The Turing Way](https://github.com/the-turing-way/the-turing-way) | Reproducible, ethical, and collaborative research practice | Broad method anchor, applied in proportion to the project |
| [pyOpenSci Python Package Guide](https://github.com/pyOpenSci/python-package-guide) | Practical public-package guidance | Used after a project has actually chosen a public-software target |
| [Scientific Python cookie](https://github.com/scientific-python/cookie) | A modern package scaffold and repository checks | Not the default for one-off analyses or small internal scripts |
| [Kedro](https://github.com/kedro-org/kedro), [Snakemake](https://github.com/snakemake/snakemake), [DVC](https://github.com/treeverse/dvc), and [DataLad](https://github.com/datalad/datalad) | Optional modular execution and data or experiment lineage | Routed only after a project demonstrates the relevant workflow or identity problem |
| [FAIR4RS](https://github.com/force11/FAIR4RS) | FAIR principles for research software | A maturity goal, not a claim that every script is FAIR or release-ready |

Coding harnesses and application-level agent frameworks are cataloged separately
in the [harness landscape](harness-landscape.md). The maintained references above
and adoption ledger below are the shared record; exploratory inventories and
individual test runs stay in local task records.

## Adoption ledger by local Skill

This ledger records conceptual influences. **Selected** means the idea is represented in the current contract. **Deferred** identifies a useful gap that needs evidence or an adapter. **Excluded** records a deliberate boundary, not unfinished work.

| Local Skill | Upstream examples | Selected now | Deferred or excluded |
| --- | --- | --- | --- |
| `cost-efficient-orchestration` (paused) | [Archived policy](../.agents/skills/cost-efficient-orchestration/PAUSED.md) | Shared verification tools remain available. | Automatic model selection and managed worker launches are paused. |
| `evidence-review` | [scientific-research-skills](https://github.com/jxtse/scientific-research-skills), [systematic review Skill](https://github.com/yananlong/codex-skills/blob/main/research/research-systematic-literature-review/SKILL.md), [TARCiS](https://www.bmj.com/content/385/bmj-2023-078384), [citationchaser](https://github.com/nealhaddaway/citationchaser), [PaperQA2](https://github.com/Future-House/paper-qa), [ASReview](https://github.com/asreview/asreview), [STORM](https://github.com/stanford-oval/storm), [SciAtlas](https://github.com/zjunlp/SciAtlas) | Progressive reading, rapid/bounded/systematic modes, domain profiles, labeled seed calibration, versioned queries and repair, supplementary citation searching, source-evidence-claim IDs, bounded gaps, contradiction checks, conclusion bounds, and stopping rules | **Deferred:** database, citationchaser, PaperQA2, ASReview, SciAtlas, and graph-view adapters. **Excluded:** comprehensive mode as the daily default, citation-only or corpus-QA completeness claims, unlogged query expansion, and graph structure or generated reports as scientific evidence |
| `hypothesis-study-design` | [ResearchAgent](https://github.com/JinheonBaek/ResearchAgent), [HypoGeniC/HypoRefine](https://github.com/ChicagoHAI/hypothesis-generation), [CKM-HypoGen](https://github.com/TaoJinkai/ckm-hypogen), [BioSkills](https://github.com/nggsam/bioskills), [Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills) | Competing hypotheses, null or artifact alternatives, falsifiable and discriminating predictions, confounders, estimand and statistical-plan fields, stable evidence and observation links, versioned findings, bounded downstream handoffs, and a human freeze point | **Deferred:** measured scoring or refinement loops and domain-specific study adapters. **Excluded:** one attractive story, coherence or graph position as evidence, required persistent workspaces, and autonomous ethics or irreversible study decisions |
| `mathematical-methods` | [research-paper-code-study](https://github.com/baizhanxu/research-paper-code-study-codex-skill), [Stan User's Guide](https://mc-stan.org/docs/stan-users-guide/index.html), [WHO Child Growth Standards](https://www.who.int/tools/child-growth-standards/standards), [lifespan normative modeling guidance](https://elifesciences.org/articles/85082), [TRIPOD+AI](https://www.bmj.com/content/385/bmj-2023-078378), [PROBAST+AI](https://www.bmj.com/content/388/bmj-2024-082505), [STARD-AI](https://www.nature.com/articles/s41591-025-03953-8), [PyTorch autograd notes](https://docs.pytorch.org/docs/stable/notes/autograd.html), and [Theorem Proving in Lean 4](https://docs.lean-lang.org/theorem_proving_in_lean4/) | One discoverable entry with an artifact-first problem map and three on-demand modules: statistical modeling; neural-network mathematics; and loss, objective, and optimization analysis. The layer preserves evidence states, estimands and dependence, code-to-operator and gradient maps, profile-specific diagnostics, counterexamples, proof obligations, and one bounded checkpointed handoff | **Deferred:** deterministic equation, statistical, gradient, and program-analysis adapters plus an independent `formal-proof-verification` Skill after repeated demand. **Excluded:** independently discoverable math leaves, recursive execution, automatic model or weight selection, patient-level diagnosis, bundled runtimes, invented specifications, and sampled behavior as universal proof |
| `scientific-data-quality` | [Frictionless Table Schema](https://specs.frictionlessdata.io/table-schema/), [scikit-learn data-leakage guidance](https://scikit-learn.org/stable/common_pitfalls.html), [W3C PROV-O](https://www.w3.org/TR/prov-o/), and [Kapoor and Narayanan](https://doi.org/10.1016/j.patter.2023.100804) | Explicit field, key, and missing-value contracts; aggregate QC states; reversible exclusion accounting; split-before-fit discipline; group, entity, and temporal leakage questions; ordered source-to-transform lineage; and honest remaining uncertainty | **Deferred:** adapters for validation frameworks, catalogs, and project pipelines. **Excluded:** one quality score, automatic cleaning, statistical inference, result interpretation, and ownership of an end-to-end pipeline |
| `paper-code-reproduction` | [research-paper-code-study](https://github.com/baizhanxu/research-paper-code-study-codex-skill), [paperReproductAgent](https://github.com/Winter-And-You-Gone/paperReproductAgent), [ReproAgent](https://arxiv.org/abs/2608.24291), [xKG](https://github.com/zjunlp/xKG), [Paper2Code](https://github.com/going-doer/Paper2Code), [DeepCode](https://github.com/HKUDS/DeepCode), [Veritas](https://github.com/ChicagoHAI/veritas), [AutoExperiment](https://github.com/j1mk1m/AutoExperiment), [SocSci-Repro-Bench](https://github.com/malizad/SocSci-Repro-Bench), [PaperBench](https://github.com/openai/frontier-evals/tree/main/project/paperbench), [ScienceAgentBench](https://github.com/OSU-NLP-Group/ScienceAgentBench), and [CORE-Bench](https://github.com/siegelz/core-bench) | Separate implementation-source and evidence-depth axes; repository source receipts; paper-derived requirements and separate reference evidence; frozen identities; semantic repair records; resource gates; stable lineage inputs; run and finding receipts; a cost ladder; distinct claim states; and independent grading | **Deferred:** automatic claim extraction, external knowledge-graph infrastructure, container/GPU runtime, benchmark adapters, and measured routing calibration. **Excluded:** generated or runnable code as reproduction proof, silent protocol downscaling, undisclosed repair identity, and one aggregate score as the whole truth |
| `scientific-results-audit` | [Results auditor](https://github.com/yananlong/codex-skills/blob/3e9e090f4c74b9188f8217cb1ec4314623770e0b/research/research-results-auditor/SKILL.md) | Compare prespecified claims, observed results, alternative explanations and changes in wording. | No automatic approval, new analyses or rewriting the original hypothesis. |
| `scientific-writing` | [Technical writing](https://github.com/yananlong/codex-skills/blob/3e9e090f4c74b9188f8217cb1ec4314623770e0b/writing/technical-writing-drafter/SKILL.md), [citation checks](https://github.com/yananlong/codex-skills/blob/3e9e090f4c74b9188f8217cb1ec4314623770e0b/research/research-systematic-literature-review/SKILL.md) | Evidence-linked prose, language consistency and optional LaTeX citation checks. | No bundled parsers or automatic submission. |
| `scientific-figure` | [Scientific Figure Design](https://github.com/qhy991/Scientific-Figure-Design), [Academic Figure](https://github.com/HututuWorks/academic-figure), [scientific-figure-skills](https://github.com/adjurtime/scientific-figure-skills), [FigRecipe](https://github.com/scitex-ai/figrecipe), [PaperVizAgent](https://github.com/google-research/papervizagent), [AutoFigure-Edit](https://github.com/ResearAI/AutoFigure-Edit), [LiveFigure](https://github.com/tsinghua-fib-lab/LiveFigure), [PlotNeuralNet](https://github.com/HarisIqbal88/PlotNeuralNet), [NN-SVG](https://github.com/alexlenail/NN-SVG), and the domain libraries above | Two-stage design/build; create, revise, rebuild, audit, and suite-audit entries; panel manifests and routing; stable semantic object and label/icon/connector bindings; separate analysis/display transforms; data-code and layout authorities; scientific/visual change records; Figure 1-N semantic contracts; editable sources; three-state QA; lineage and domain checks | **Deferred:** manifest validators, format inspectors, executable adapters, reusable templates, and tested domain recipes. **Excluded:** a standing figure-agent crew, one mandatory authoring format, PDF as the only source, raster-first exact figures, image models inventing data or anatomy, pixel similarity or visual polish as scientific validity |
| `research-software-lifecycle` | [rrtools](https://github.com/benmarwick/rrtools), [Copier](https://github.com/copier-org/copier), [Cruft](https://github.com/cruft/cruft), [research-lab-notebook](https://github.com/osteele/research-notebook), [UW-SSEC Savvy](https://github.com/uw-ssec/savvy), [scientific-agents](https://github.com/K-Dense-AI/scientific-agents), [The Turing Way](https://github.com/the-turing-way/the-turing-way), [CodeRefinery](https://github.com/coderefinery/documentation), [pyOpenSci](https://github.com/pyOpenSci/python-package-guide), [Scientific Python cookie](https://github.com/scientific-python/cookie), [Kedro](https://github.com/kedro-org/kedro), [Snakemake](https://github.com/snakemake/snakemake), [DVC](https://github.com/treeverse/dvc), [DataLad](https://github.com/datalad/datalad), [showyourwork](https://github.com/showyourwork/showyourwork), [FAIR4RS](https://github.com/force11/FAIR4RS), and [JOSS](https://github.com/openjournals/joss) | A living research-software container with a continuous accepted baseline; one bounded capability increment at a time; explicit separation of purpose/reuse from execution shape; reviewed frame migration; proportionate engineering; optional tool routing; reproducibility receipts; and bounded research-lineage links | **Deferred:** executable scaffold, migration, workflow, data-lineage, release, container, and HPC adapters until real projects justify them. **Excluded:** automatic template merging, a large persistent state machine, a second evidence database, standing software agents, packaging every script, and mandatory public, FAIR, workflow, data-version, container, or HPC machinery |

The optional references draw on four ideas. [Neuroimaging expertise](https://github.com/K-Dense-AI/scientific-agents/blob/98c7fae46648724e1a43a1f2b207b0c82fcc462e/scientific-agents/neuroimaging-scientist/skills/neuroimaging-scientist/SKILL.md) connects acquisition to inference, with [BIDS](https://bids-specification.readthedocs.io/en/stable/common-principles.html) and [NiBabel](https://nipy.org/nibabel/coordinate_systems.html) informing scan identity and spatial checks. [DataLad](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/datalad/SKILL.md) illustrates versioned inputs. [Research Notebook](https://github.com/osteele/research-notebook/blob/90d680724f08546988a07669e924b98766f64c1c/CHANGELOG.md) informs dated decisions. [Figure Design](https://github.com/qhy991/Scientific-Figure-Design/blob/f1f0fd5eadbc121108eb923755d653f8dbcaf177/SKILL.md) informs the comparison of captions and figures with the abstract. These references require no third-party installation.

An item moves from **deferred** to **selected** only after a real task shows value, the smallest useful contract or adapter is identified, licensing is checked, and cost and verification evidence are recorded. This prevents the repository from measuring progress by Skill count.

## Known gaps, not placeholder Skills

- Strict proof production and proof-assistant verification are explicit Future
  Work. The mathematical Skill and its modules may record definitions, assumptions,
  informal derivations, counterexamples, and proof obligations, but must return
  `formal-proof-gap` when a machine-checked proof is required.
- Mathematical, statistical, literature, plotting, reproduction, and software
  runtimes do not yet have tested portable adapters.
- Cost, token, latency, and quality savings remain unmeasured claims; route receipts now define the forward data contract, but repeated accepted-work calibration and an authoritative cost source are still needed.

The proof gap becomes an independent `formal-proof-verification` Skill only
after repeated real tasks justify a stable theorem language, formal translation
contract, proof-assistant environment, trusted-library boundary, and
machine-check receipt. These are candidates for evidence-driven additions,
not permission for existing Skills to expand silently.

## What BoundedFreedom adds

The projects above are often strongest at one part of the lifecycle. BoundedFreedom adds a small coordination layer across them:

1. Choose one method for the current question and open specialized references only when needed.
2. Keep permissions and acceptance criteria explicit. Leave model and reasoning settings to the user and host.
3. Link the original question, observations, claims and written conclusions. Record uncertainty and contradictory evidence.
4. Preserve accepted research software baselines when extending or migrating a project.

These are design choices and working contracts. Their real cost and quality benefits still need evidence from repeated use, not only repository documentation.

## Credit and reuse policy

- Credit conceptual influences with a direct link and a short statement of what was learned.
- Before copying or adapting text, code, prompts, templates, icons, or data, record the exact source version and review its license. Preserve any required notices.
- Keep third-party tools optional unless a frozen task needs them. A useful upstream project does not automatically become a dependency or a Skill.
- Do not imply that an upstream author endorses BoundedFreedom.
- Record substantial source adoption or replacement in one task record, together with verification and remaining uncertainty.

## Upstream watch policy

This page is also the human-readable watchlist. Review it before a substantial Skill change and on a light periodic schedule.

For each relevant update, check:

- release notes or important default-branch changes;
- method, interface, or evaluation changes that affect a local contract;
- license or attribution changes;
- maintenance status and reproducible evidence, not star count alone;
- whether the smallest useful idea should be adopted, deferred, or rejected.

Upstream changes should create a review item, not an automatic merge. Chief records the reviewed version, the local effect, verification, and the decision. **GitHub Star** is useful for acknowledgement and discovery; **Watch releases** or a scheduled review is the update signal.

Research Skill sources reviewed on 2026-12-29. Other catalog entries retain the 2026-09-06 snapshot.
