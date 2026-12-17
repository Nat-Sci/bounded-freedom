# BoundedFreedom

> **Boundaries turn capability into reliable action.**

Current package: **v0.12.1 — Quality First**.

Chief defines a failure test and hands each code implementation loop to a fitting writer. Prefer Luna for light discovery and Terra for frozen implementation. Use the [worker launcher](.agents/skills/cost-efficient-orchestration/host-model-routing.md#worker-launch) and one [usage receipt](.agents/skills/cost-efficient-orchestration/resource-receipt.md) with model-weighted Standard estimates. Run deterministic commands and fix non-code typos directly. Return an unsupported required launch to Chief for an explicit exception.

![BoundedFreedom research cover showing MRI anatomy, cortical networks, evidence verification, and human judgment](docs/assets/bounded-freedom-neuro-research-cover.png)

Modern AI models can already do a great deal. In long research tasks, the bottleneck is often not access to a stronger model but using available capability well. Packing retrieval, paper reading, coding, and scientific judgment into one strongest-model context can increase token use while blurring ownership and verification.

BoundedFreedom is a small, constraint-first control layer for AI-assisted research and engineering. Its **Chief** keeps the goal and final judgment, sends ordinary work through the General route, loads one specialized research or mathematical Skill only when needed, and selects execution scope and model effort separately for each bounded unit.

The model sets what may be possible, context sets what it can see, and the harness sets what it may do, what it must protect, how it gets feedback, and how its work is checked. Sources, evidence, claims, hypotheses, code, figures, and software remain linked so the work can be reviewed and recovered. BoundedFreedom does not replace scientific tools or project-owned rules.

## Recommended: let each model work in its strongest context

> **Use one context to act, and another to think again.**

Model capability is used more fully when execution and interpretation do not
compete for the same context.

For research that moves from computation to scientific judgment, BoundedFreedom
recommends an optional two-context loop. Use Codex close to the real repository,
data, runtime, diffs, and tests; then pass a compact evidence packet to a fresh
ChatGPT conversation for interpretation, competing explanations, challenge, and
decision compression. After the human freezes a decision, return its bounded
change request to Codex for implementation and re-verification.

```text
Codex: inspect -> run -> test -> retain evidence
                         |
                         v
              compact Research Handoff Packet
                         |
                         v
ChatGPT: interpret -> challenge -> compare -> decision memo
                         |
                         v
Human: review the decision memo -> freeze the next action
                         |
                         v
Codex: implement -> reproduce -> verify
                         |
                         v
Human: accept the scientific claim
```

The handoff carries the question, source and data snapshot, method and parameters,
positive and negative results, checks, evidence-linked claims, prohibited
interpretations, and open decisions—not raw logs or the whole conversation. This
separation keeps execution noise out of scientific reasoning and gives important
judgments a fresh pass. It is cost-efficient only when the packet is compact;
duplicating the full context spends more tokens rather than fewer.

This remains one accountable chain, not two competing Chiefs. Codex owns the
execution evidence, ChatGPT provides a bounded interpretation or review pass, and
the human owns final scientific acceptance. Routine work should stay in Codex;
use the cross-interface loop at high-value interpretation and decision points.
The current pairing follows the tool-facing and evidence-synthesis patterns in
the official [Codex use cases](https://developers.openai.com/codex/use-cases) and
[ChatGPT research use cases](https://learn.chatgpt.com/use-cases?team=research);
the same boundary can be adapted to other compatible hosts.

## Repository activity

[![Commits in the generated main snapshot](https://raw.githubusercontent.com/Nat-Sci/bounded-freedom/repository-activity/repository-activity.svg?schema=2)](https://github.com/Nat-Sci/bounded-freedom/blob/repository-activity/repository-activity.svg)

The card counts all commits reachable from its displayed source SHA on `main`,
grouped by **committer-date** in Asia/Shanghai (UTC+08), using the finest
calendar interval that keeps the bar count within the configured limit: day,
Monday-based week, aligned two-week period, month, quarter, half-year, or year.
If those still exceed the limit, it falls back to an aligned multi-year interval.
It spans the history's earliest commit date through the refresh date (or a later
commit timestamp). The source SHA and generation time identify the exact snapshot;
compare with that revision, not a newer commit list.

[Generation](.github/workflows/update-repository-activity.yml) runs after `main`
changes and once daily, publishing only to a separate image branch. The card is
a static image: refresh an already open README to load updates, and allow for
the raw image's five-minute cache. Click the card to inspect the generated file.
Activity is a maintenance signal, not a research-quality score.

## The small portable core

| Layer | Source of truth |
| --- | --- |
| Human, scientific, privacy, and evidence boundaries | `CONSTITUTION.md` |
| Chief routing, six research methods, and one mathematical entry with three on-demand modules | `.agents/skills/` |
| Host discovery, roles, permissions, and model syntax | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.codex/` |
| Data, methods, execution, and acceptance for a real study | The working project's own instructions |

The Constitution and Skills are portable. Host files stay thin, and project facts remain with the project.

## One dispatcher, four separate decisions

The [orchestration dispatcher](.agents/skills/cost-efficient-orchestration/SKILL.md) separates task method, execution contract, model/effort, and S0–S4 assurance. Chief retains intent and acceptance; Scout supplies facts, Builder coordinates accepted boundaries, Coder owns narrow edit-test-repair, and Reviewer supplies independent evidence.

The current conversation stays in charge. A separate Sol/max entry is available on explicit request. Do not load a worker catalog for direct work. Use [the host matrix](.agents/skills/cost-efficient-orchestration/host-model-routing.md#canonical-task-kind-matrix) when delegation earns its handoff. Preserve useful context and evidence across [phases](.agents/skills/cost-efficient-orchestration/hierarchical-routing.md#phase-control).

例如：“按刚才定好的范围继续。”范围清楚时，直接沿用本对话，无需手写交接或再次确认。若明确要求 Sol/max 但当前实际配置不匹配或未知，先暂停依赖该配置的工作，在当前窗口选择模型和推理强度，下一轮再核实。另例：“请在这个项目新建 Sol/max 任务并继续。”只有明确要求新任务并授权模型时才创建；Chief 直接整理最少必要上下文。规划咨询不是第二个 Chief。[Single-Chief protocol](.agents/skills/cost-efficient-orchestration/host-model-routing.md#single-chief-cross-entry) 保留科学与人工确认边界。

只核实时，可问：“当前实际模型和推理强度是什么？本轮有哪些有证据的真实工作代理？安装版本和已加载策略分别是什么状态？”仅据本轮证据报告，历史或无法核实的状态标为未知；核实本身不创建代理、不更改设置。安装文件不等于已加载策略。

After installation, from the target project directory, a human can start the purpose-built fresh interactive entry with:

```sh
sh "$HOME/.agents/skills/cost-efficient-orchestration/scripts/start-sol-chief.sh"
```

Optional `--handoff FILE` remains available for an existing brief; ordinary continuation needs no file. This is an explicit entry, not an automatic scheduler.

The [per-turn resource receipt contract](.agents/skills/cost-efficient-orchestration/resource-receipt.md) also applies to tool-using and worker turns without orchestration. Installed Codex and Claude global instructions apply across projects; Gemini imports project `AGENTS.md`. Other apps and portable-only hosts must bind the contract into an always-loaded instruction layer for turns without a selected skill. Existing sessions and apps cannot be forced to reload it.

For substantial work show a short route, report material changes and close with the outcome. Record detailed launch information only when relevant. After tool use or worker participation always include the per-turn resource receipt. Load references as needed.
- [Task kinds, offline pair resolution, effort, launch permissions and quota](.agents/skills/cost-efficient-orchestration/host-model-routing.md#canonical-task-kind-matrix).
- [Roster, single-writer budgets, recovery, policy freshness and usage cohorts](.agents/skills/cost-efficient-orchestration/operations-and-lifecycle.md).
- [Implementation ownership, direct exceptions, targeted production verification and artifact-state review](.agents/skills/cost-efficient-orchestration/hierarchical-routing.md#balanced-gate-and-direct-work).
- [Scientific assurance](.agents/skills/cost-efficient-orchestration/scientific-risk.md).

## Quality First

A green build checks execution. Test the behavior that matters, including an example where a wrong implementation would fail. For research, compare the proposed explanation with a plausible rival. Report unresolved claims when evidence cannot distinguish them.

Use the [routing matrix](.agents/skills/cost-efficient-orchestration/host-model-routing.md#canonical-task-kind-matrix) for delegated work. Ordinary review stays at Sol/high. A justified method or counterexample review can use Sol/max in that same slot. Escalate to Astra only for a documented integration conflict. Preserve mandatory independent review and human acceptance.

[Record outcomes](.agents/skills/cost-efficient-orchestration/quality.md#local-comparison) once per substantial task when permitted. The final Codex receipt can also save the anonymous observation locally. Compare like tasks by version and adoption, including first-pass acceptance, rework, confirmed findings, evidence and seven-day recurrence. Keep routine answers free of scorecards.

Give one owner each separable search, edit or review. Let a project validator or the [batch helper](.agents/skills/cost-efficient-orchestration/operations-and-lifecycle.md#one-terminal-receipt) handle fixed checks and waiting. Chief reads one result and reopens only missing, failed or changed evidence.

## Seal milestones: turn history into reusable assets

Keep durable user preferences separate from project decisions. Prefer the current instructions over old preferences. Recheck changing facts against the host or repository. A saved model name, past quota, local workaround or remembered launch cannot authorize work or prove current behavior. Carry accepted evidence forward without replaying the whole conversation.

Before expansion, seal the prior boundary with acceptance evidence or record blockers. Carry a compact artifact/evidence index, scoped decisions, and next handoff instead of raw histories. The [milestone protocol](.agents/skills/cost-efficient-orchestration/operations-and-lifecycle.md#milestone-consolidation) owns retention, reopening, and conditional tool extraction.

## General, six research Skills, and one mathematical entry

| Task method | Chief | Scout, usually fast | Coder, usually fast | Builder, usually balanced | Reviewer, usually strong |
| --- | --- | --- | --- | --- | --- |
| General repository work | Frame, route, integrate, decide | Locate files and dependencies | Make a frozen narrow edit | Coordinate logic and interfaces | Audit consequential evidence |
| [`evidence-review`](.agents/skills/evidence-review/SKILL.md) | Freeze boundary and synthesize | Search, deduplicate, screen, extract | Fixed ledger or export only | Retrieval tooling moves to software work | Audit systematic or novelty claims |
| [`hypothesis-study-design`](.agents/skills/hypothesis-study-design/SKILL.md) | Compare hypotheses and freeze decisions | Extract evidence, assumptions, confounders | Frozen calculation scripts only | Simulations use the general build route | Audit causal and statistical logic |
| [`scientific-data-quality`](.agents/skills/scientific-data-quality/SKILL.md) | Freeze data purpose, contract, and acceptance | Inventory schema, provenance, and checks | Add one deterministic validator | Coordinate QC and lineage plumbing | Audit consequential leakage or exclusions |
| [`paper-code-reproduction`](.agents/skills/paper-code-reproduction/SKILL.md) | Freeze protocol and assign status | Map claims, code, data, dependencies | Repair environment or smoke path | Build coordinated claim-level execution | Grade protocol and claim evidence |
| [`scientific-figure`](.agents/skills/scientific-figure/SKILL.md) | Freeze the visual argument | Locate data, assets, provenance | Make a narrow plotting edit | Build panels or editable schematics | Audit scientific and visual meaning |
| [`research-software-lifecycle`](.agents/skills/research-software-lifecycle/SKILL.md) | Grow a verified software container | Inventory baseline and tool fit | Add one frozen capability | Coordinate increments or frame migration | Audit baseline, migration, and release boundary |

The mathematical layer adds a reconstruction-first bridge between a real
research question and its data or code:

```text
paper + code + data + frozen claim or hypothesis
        ↓
mathematical-methods/                      one installed directory
├── SKILL.md                               discoverable entry
└── references/
    ├── problem-map.md                     default stage
    ├── statistical-model-analysis/        on demand
    ├── neural-network-mathematical-analysis/  on demand
    └── loss-objective-optimization/       on demand

strict proof request -> formal-proof-gap
```

| Mathematical stage | Owns | Typical profiles or handoff |
| --- | --- | --- |
| [`mathematical-methods`](.agents/skills/mathematical-methods/SKILL.md) / problem map | Reconstruct existing variables, equations, assumptions, constraints, and claim-equation-code-data links | Stop if answered; otherwise select at most one module |
| [Statistical module](.agents/skills/mathematical-methods/references/statistical-model-analysis/method.md) | Estimands, dependence, model specification, uncertainty, diagnostics, sensitivity, and claim support | Cross-sectional, longitudinal, developmental/normative, or clinical-prediction profile |
| [Network module](.agents/skills/mathematical-methods/references/neural-network-mathematical-analysis/method.md) | Functional structure, information and gradient paths, invariance, identifiability, stability, counterexamples, and proof obligations | Freeze an architecture decision or return `formal-proof-gap` |
| [Loss and optimization module](.agents/skills/mathematical-methods/references/loss-objective-optimization/method.md) | Loss terms, reductions, weights, constraints, surrogate alignment, gradient incentives, and degeneracy | Freeze one objective or optimization change for later implementation |

This is a routing map, not a standing team. Chief normally works alone or
selects one cell. One bounded work unit has one discoverable method Skill and,
inside the mathematical entry, at most one active module. Infant development
and AD diagnostic/prediction are bounded statistical profiles, not catch-all
top-level agents. S3/S4 require independent review, and S4 also requires human
acceptance. Detailed ownership and overlap rules live in
[Skill coordination](docs/skill-coordination.md).

Research handoffs retain only the needed slice of a shared lineage:

```text
source -> evidence -> claim -> gap -> hypothesis -> study
                                  -> mathematical contract -> proof obligation
data source -> contract / QC / leakage gate -> model -> run -> finding
                                                            -> code / figure / software
```

The [research-lineage contract](.agents/skills/cost-efficient-orchestration/research-lineage.md) preserves traceability without loading an entire project history into every task.

## Staged package release

From the BoundedFreedom checkout, stage the reviewed files with Git, including new files. Run the verifier with Python 3.11+ on macOS or Linux:

```sh
python3 scripts/release.py
```

For an authorized commit and push, run the same checks and publish in one invocation:

```sh
python3 scripts/release.py --commit --message "Describe the reviewed change" --push
```

Add `--deploy-target "$HOME" --host all` when local installation is also authorized. To bind an existing review to its exact candidate, pass `--expect-tree` with the full `tree` from the earlier receipt. Other projects use their own release commands.

The verifier tests the staged tree in an isolated checkout and preserves unstaged work. Its default suites are `installer`, `routing`, `deployment`, `launch`, `resources`, and `release`. Select a narrower scope with repeated `--check NAME` options. Passing evidence lives in this checkout’s Git metadata and is reusable only for the same tree, check, runner and execution context. Use `--fresh` when external inputs or assurance requirements change.

Before publication, the verifier checks added text and changed paths for account-specific home paths and runs Git’s whitespace checks on the staged change. Before a push it also inspects the commits that would leave for the observed remote ref, including changes reverted later in the range. At a new destination, historical commits receive the home-path check and the staged change receives the whitespace check. Failures report a reason without reproducing private text.

One terminal JSON receipt reports the commit, remote match, checks executed or reused, elapsed time, and each requested action. Keep waiting inside the [tool execution](.agents/skills/cost-efficient-orchestration/operations-and-lifecycle.md#one-terminal-receipt). `READY` goes to Chief for acceptance. `REPAIR` returns a failing check to its writer. `DECISION` identifies scope changes, ambiguous state or ref conflicts. A retry recognizes a completed commit or a matching remote ref. An ambiguous push is checked against the actual push destination before returning. Git hooks and non-fast-forward protection remain active. Independent external Git operations can still change state between checks, so the receipt records observed side effects.

When publishing and deploying together, the tool confirms the remote before applying the local update. Deployment uses the durable checkout and `deploy-verify.py`. `deployment_evidence` records the verified policy fingerprint, target host kind, file status, and unmanaged-content preservation when applied. A matching target is reported as already complete. If deployment fails after a push, the receipt preserves the push result. File verification reports `live_route=not_run`.

## Install and use

Preview the default Codex installation:

```sh
./scripts/install-global.sh --dry-run
```

Select `--host portable`, `claude`, or `all` when needed, then replace `--dry-run` with `--install`. After pulling updates, use `--update`; use `--status` for a read-only check. Installer output reports the package version and edition so linked Skills and managed host instructions can be checked against the repository revision.

Before spawning a native Codex Scout or Reviewer, verify the parent's effective read-only filesystem permissions. The child repeats the check at startup. A separately bound CLI run can supply the required sandbox and approval policy. See [effective read-only permissions](.agents/skills/cost-efficient-orchestration/host-model-routing.md#effective-read-only-permissions).

For routine deployment verification, use one compact batch:

```sh
python3 scripts/deploy-verify.py --check
python3 scripts/deploy-verify.py --apply --format json
# Isolated target; the default target is the user's home directory.
python3 scripts/deploy-verify.py --apply --target-root <temporary-target>
```

[deploy-verify.py](scripts/deploy-verify.py) defaults to read-only checking and
uses the existing installer for explicit `--apply`; `--host` has the same choices.
It captures installer logs in memory and returns a compact text or JSON receipt
with source version/commit (or `unknown`), deployment file consistency,
unmanaged-content preservation on apply, and `live_route=not_run`. Missing,
stale, conflicting, failed, or unexpected results return nonzero. Apply compares
unmanaged instruction/configuration bytes, the entire Codex proxy file, and
unmanaged entries directly in installer-facing Skill/role directories; it never
reads personal histories. It neither rolls back partial installer failures nor
changes proxy settings, calls models, polls quotas, or restarts applications.
The commit identifies source HEAD; it does not certify a clean working tree.
Chief inspects changed/failed evidence and sufficient returned checks. An
unchanged, already-reviewed S1 deployment needs no mandatory Reviewer or model
smoke cycle; changed launch behavior or unknown discovery may need a separately
scoped fresh-context live-route check. S3/S4 review gates still apply.

> **Open tasks keep their original host instructions.** At the next safe boundary, run the checkpoint below in that session. A window that still follows old instructions may need one explicit request to do this. Keep the task and context. Never interrupt running work to refresh.

```sh
sh "$HOME/.agents/skills/cost-efficient-orchestration/scripts/codex-runtime-metadata.sh" --checkpoint
```

For `read_and_reconcile`, read the supplied rules and reconcile the active method before reporting `host=stale / phase=refreshed`. Reuse the acknowledgement only in the same retained context. [Checkpoint rules](.agents/skills/cost-efficient-orchestration/operations-and-lifecycle.md#policy-freshness-and-usage-cohorts) distinguish a scoped refresh from a fresh task or host reload. Unverified deployments cannot supply refresh instructions.

If `codex doctor` reports that HTTPS works but the Responses WebSocket times out while macOS has an active manual HTTP(S) proxy, preview and then import that proxy into a marked Codex `.env` block:

```sh
./scripts/install-global.sh --dry-run --host codex --codex-proxy system
./scripts/install-global.sh --update --host codex --codex-proxy system
```

The proxy address is detected at installation time and is never stored in the repository or printed by the installer. Existing user-owned proxy variables cause a safe stop. Use `--codex-proxy remove` to remove only the managed block, and restart Codex after either change. The option is explicit because a local proxy may later stop or move; ordinary installations leave network settings unchanged. An HTTP-only custom provider was verified as a fallback but is intentionally not installed because changing provider identity is more invasive than repairing the existing WebSocket route.

The installer links Skill directories back to this clone, installs Codex role
TOMLs from the explicit [role manifest](install/codex-role-files.txt) as managed regular files, and updates marked global blocks. `--update`
migrates the previous repository-owned role links: Codex can display symlinked
profiles but its secure launch reader rejects them. Foreign links, unmanaged
files, and locally modified managed role files are preserved as conflicts.
Only the current four roles are managed; files outside the role manifest are
left untouched.
Refresh the installation after changing role profiles; Skill links still follow
the checkout. The installer does not copy the repository into every project and
does not require Python.

`--status` checks files, not live routing. Verify the next suitable real task outside this source repository, where local profiles cannot mask a broken personal installation. [Launch verification](.agents/skills/cost-efficient-orchestration/host-model-routing.md#a-named-role-is-visible-but-cannot-start) covers effective permissions, pair evidence, and failed launches; [entry receipts](.agents/skills/cost-efficient-orchestration/SKILL.md#one-visible-start-receipt) govern Codex runtime/freshness probes and other-host unknowns.

A working project normally keeps only its local instruction file, one `tasks/` record for consequential work, and truly necessary host overrides. The user starts a normal task; Chief performs the routing.

### Shared package versus local records

This repository versions reusable Skills and references, host adapters, the
installer, regression tests, current documentation, and `tasks/TEMPLATE.md`.
Historical task records, one-off smoke-test output, and personal usage analyses
are local working material, not package releases: `tasks/` (except its template),
`docs/usage-analysis/`, and generated test-output directories are ignored.
Keep consequential local task records when required, but do not force-add them
or link shared documentation to them. Promote only durable, relevant decisions
into the maintained package documentation.

Removing an already tracked record from Git does not erase earlier commits.
The cleanup preserves files in the checkout performing it; other clones receive
deletions on pull, so back up any records needed there before updating.

## Compatibility and current boundary

The portable core follows the open [Agent Skills specification](https://agentskills.io/specification). Compatible hosts can use `.agents/skills` directly; Claude Code receives links in its native Skill location; other systems may need a thin adapter. Codex remains the reference implementation because the execution-role profiles under `.codex/` are already configured. See the [harness landscape](docs/harness-landscape.md) for the exact boundary.

Current routing policies live in the [canonical routing policy](.agents/skills/cost-efficient-orchestration/host-model-routing.md#canonical-task-kind-matrix). Earlier releases introduced the four unpinned roles, task-kind/subtype selection, explicit launch controls, freshness/cohort receipts, quota distinctions, secure-readable role copies, optional proxy adapter, and conditional method/hierarchical routing. Historical fixtures and usage retain their recorded models.

Installation, successful child launch, and configured/runtime pair verification remain distinct. Use a newly loaded task and suitable real unit outside this source repository after updates; linked Skills without refreshed profiles are partial deployment. See [launch adapter verification](.agents/skills/cost-efficient-orchestration/host-model-routing.md#a-named-role-is-visible-but-cannot-start).

Strict proof production and
proof-assistant verification remain explicit Future Work: the mathematical
entry can record proof obligations but must not certify them. Databases,
plotting libraries,
mathematical runtimes, reproduction runtimes, and benchmarks remain optional.
Token, latency, quality, and scientific benefits still need repeated real-task
measurement rather than promotional percentages.

## Documentation and credits

- [Constitution](CONSTITUTION.md): non-negotiable boundaries.
- [Orchestration Skill](.agents/skills/cost-efficient-orchestration/SKILL.md): live selection algorithm.
- [Skill coordination](docs/skill-coordination.md): ownership, handoffs, and explicit Future Work.
- [Markdown math](docs/markdown-math.md) covers formula rendering and verification for any Markdown file.
- [Harness landscape](docs/harness-landscape.md): host compatibility and adopted control ideas.
- [Ecosystem and credits](docs/ecosystem-and-credits.md): related work and the selected, deferred, and excluded ledger.
- [Public Wiki](https://github.com/Nat-Sci/bounded-freedom/wiki): shorter navigable introduction.

Upstream work is credited and reviewed, never merged automatically. Stars acknowledge useful work; releases and scheduled reviews are the update signal.
