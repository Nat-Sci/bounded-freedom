# Skill coordination

Choose the entry by the requested result. A study name, file extension or programming language alone cannot identify the right method. Ordinary explanations, Markdown formatting, routine code fixes, Git operations and installation can proceed directly. Leave model choice, reasoning effort and delegation to the host and user.

## Method ownership

| Example request | First method | Evidence to retain |
| --- | --- | --- |
| 查找婴幼儿发育轨迹的既有研究，比较证据强弱 | `evidence-review` | Search scope, screened sources, supported claims and gaps |
| 设计能区分两种退化机制的消融实验 | `hypothesis-study-design` | Rival explanations, predictions, controls and a decision rule |
| 同一受试者的不同随访是否跨了训练集和测试集？ | `scientific-data-quality` | Unit of independence, split checks, exclusions and unknowns |
| 对照论文与实现，解释当前损失函数对哪些分支有梯度 | `mathematical-methods` | Equation, variables, implementation links and a discriminating check |
| 复现论文表格中的指定指标并解释差距 | `paper-code-reproduction` | Target observable, versioned inputs, tolerance and discrepancy |
| 检查脑图方向、图例与原始结果是否一致 | `scientific-figure` | Data bindings, display transforms and rendered checks |
| 迁移科研软件并确认原有结果仍能重现 | `research-software-lifecycle` | Accepted baseline, migration boundary and regression evidence |

## One mathematics entry

Start with the [problem map](../.agents/skills/mathematical-methods/references/problem-map.md) when the existing claim, code and data need to be aligned. Stop if the map answers the question. Load one module for the next unresolved issue.

- [Statistical model analysis](../.agents/skills/mathematical-methods/references/statistical-model-analysis/method.md) handles cross-sectional, longitudinal, developmental and clinical prediction questions. Preserve the estimand, observation unit, assumptions and validation boundary.
- [Network analysis](../.agents/skills/mathematical-methods/references/neural-network-mathematical-analysis/method.md) traces information paths, invariances and possible failure mechanisms.
- [Loss and optimization](../.agents/skills/mathematical-methods/references/loss-objective-optimization/method.md) checks terms, reductions, gradient paths and alignment with the scientific goal.

## Common handoffs

- For an infant follow-up analysis, check subject identities and missing visits with data quality before estimating change with the statistical module. If the data contract is already accepted, reuse it.
- For an AD prediction study, use study design to define the population and endpoint. Use data quality for subject or site leakage, then statistics for calibration and external validation. Record limits on clinical interpretation.
- For a failed replication, establish the target number and discrepancy first. Inspect the loss only if the evidence points to a mismatch in objectives. A request to fix a Python import alone needs no scientific method.
- For a figure built from accepted estimates, verify the plotted quantities and final rendering. Reopen inference only if a substantive uncertainty affects the claim.

Pass the accepted result, evidence pointers, uncertainty and next question. Keep one method active per step. Follow project permissions, independent review requirements and human acceptance boundaries. The archived dispatcher supplies no active instructions.

## Future Work: formal proof verification

Strict proof production and machine-checked verification remain an explicit
capability gap. The current mathematical Skill and its modules may state definitions, assumptions,
lemmas, proof obligations, informal derivations, numerical evidence, and
counterexamples, but they must return `formal-proof-gap` when acceptance
requires a proof-assistant-checked theorem.

Add an independent `formal-proof-verification` Skill only after real tasks
repeatedly require it and the repository can freeze:

- the supported theorem language and proof assistant;
- the translation contract from paper/code objects into formal definitions;
- trusted assumptions, imported libraries, environment identity, and build
  command;
- the machine-checked artifact and kernel verification receipt;
- the boundary between proof of a formal statement and applicability to the
  scientific or clinical system.

Lean is a plausible future adapter, not a current dependency or certification
claim. Scientific writing also remains a separate unimplemented method. These
gaps are not permission for another Skill to expand silently.
