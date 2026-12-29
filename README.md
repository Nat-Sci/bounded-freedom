# BoundedFreedom

> **Boundaries turn capability into reliable action.**

Current package: **v0.14.0 — Quality First**.

**Research methods are active. Automatic model selection is paused.** Choose a Skill by the scientific result you need. Your host and personal settings control the model and reasoning effort. Ordinary questions, code edits and Git operations can proceed directly.

![BoundedFreedom research cover showing MRI anatomy, cortical networks, evidence verification, and human judgment](docs/assets/bounded-freedom-neuro-research-cover.png)

## Choose a research method

| Requested result | Skill |
| --- | --- |
| Literature search, evidence assessment or a gap map | [evidence-review](.agents/skills/evidence-review/SKILL.md) |
| Competing hypotheses, testable predictions or a study plan | [hypothesis-study-design](.agents/skills/hypothesis-study-design/SKILL.md) |
| Data contract, exclusions, missingness, split or leakage checks | [scientific-data-quality](.agents/skills/scientific-data-quality/SKILL.md) |
| Mathematical formulation, statistical analysis, network behavior or loss analysis | [mathematical-methods](.agents/skills/mathematical-methods/SKILL.md) |
| Comparison of a paper's claims with an implementation and results | [paper-code-reproduction](.agents/skills/paper-code-reproduction/SKILL.md) |
| Whether a result supports the proposed conclusion | [scientific-results-audit](.agents/skills/scientific-results-audit/SKILL.md) |
| Scientific figures or a paper-wide review of figures, tables and captions | [scientific-figure](.agents/skills/scientific-figure/SKILL.md) |
| A manuscript, bilingual revision, reviewer response or citation check | [scientific-writing](.agents/skills/scientific-writing/SKILL.md) |
| Existing research assets, experiment decisions, software baselines or releases | [research-software-lifecycle](.agents/skills/research-software-lifecycle/SKILL.md) |

These nine entries load [specialized references](docs/skill-coordination.md#on-demand-references) only when needed. For example, if a draft claims better individual identification from lower reconstruction loss, audit that inference first. Carry the supported finding and its limits into the draft. A straightforward wording change can proceed directly.

The four Codex roles retain their permission boundaries. The package leaves the subagent model and effort defaults commented out. The [archived dispatcher](.agents/skills/cost-efficient-orchestration/PAUSED.md) has no discoverable Skill entry. Its pause marker blocks model selection, managed worker launches and the dedicated Sol launcher. Standalone verification and release tools remain available. Host-native delegation can still occur.

## Check existing work before a new experiment

Start at the project index and follow the run record to a verified field or table row. Check the population, version, intervention, time point and contrast. A one-arm estimate may have the same value as the difference between arms. Cite the exact comparison. Reuse completed results, check active or failed attempts and identify what would justify a new run. Keep independent replication explicit.

The [decision guide](.agents/skills/research-software-lifecycle/references/experiment-decisions.md) includes an optional read-only lookup for aggregate JSON. Keep decisions with the original project records. No extra database, model or background scan is required.

## Review and retain evidence

The working project owns its data, methods and acceptance criteria. Keep sources, checks and decisions linked using the [research lineage guide](.agents/skills/cost-efficient-orchestration/research-lineage.md). For a consequential interpretation, a separate review can use a short packet with the question, inputs, method, results, counterevidence and uncertainty. Keep raw histories private. S3 and S4 require independent review. S4 also requires human acceptance.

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

## Seal milestones: turn history into reusable assets

Keep durable user preferences separate from project decisions. Prefer the current instructions over old preferences. Recheck changing facts against the host or repository. A saved model name, past quota, local workaround or remembered launch cannot authorize work or prove current behavior. Carry accepted evidence forward without replaying the whole conversation.

Before expansion, seal the prior boundary with acceptance evidence or record blockers. Carry a compact artifact/evidence index, scoped decisions, and next handoff instead of raw histories.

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

One JSON receipt reports the commit, remote match, checks, elapsed time and requested actions. Review the result before retrying. The tool checks ambiguous pushes against the push destination and preserves Git hooks and non-fast-forward protection.

When publishing and deploying together, the tool confirms the remote before applying the local update. Deployment uses the durable checkout and `deploy-verify.py`. `deployment_evidence` records the verified policy fingerprint, target host kind, file status, and unmanaged-content preservation when applied. A matching target is reported as already complete. If deployment fails after a push, the receipt preserves the push result. File verification reports `live_route=not_run`.

## Install and use

Preview the default Codex installation:

```sh
./scripts/install-global.sh --dry-run
```

Select `--host portable`, `claude`, or `all` when needed, then replace `--dry-run` with `--install`. After pulling updates, use `--update`; use `--status` for a read-only check. Installer output reports the package version and edition so linked Skills and managed host instructions can be checked against the repository revision.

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

### Activating updated methods

Verify discovery in a fresh session. A personal Skill disable or an `AGENTS.override.md` file can still suppress updated instructions. The installer preserves personal configuration. Check for overrides before assuming all windows have adopted an update.

In an existing Codex conversation, wait for a safe checkpoint. Ask the session to reload the current research instructions and the relevant Skill while preserving the task. The following optional check returns updated instructions when it detects a stale installation context.

```sh
sh "$HOME/.agents/skills/cost-efficient-orchestration/scripts/codex-runtime-metadata.sh" --checkpoint
```

A checkpoint can refresh the instructions used for the next step. It cannot replace a host's loaded catalog or erase earlier context.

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

Proof-assistant verification remains an explicit [capability gap](docs/skill-coordination.md#future-work-formal-proof-verification). External tools and databases are optional.

## Documentation and credits

- [Constitution](CONSTITUTION.md): non-negotiable boundaries.
- [Skill coordination](docs/skill-coordination.md): ownership, handoffs, and explicit Future Work.
- [Markdown math](docs/markdown-math.md) covers formula rendering and verification for any Markdown file.
- [Harness landscape](docs/harness-landscape.md): host compatibility and adopted control ideas.
- [Ecosystem and credits](docs/ecosystem-and-credits.md): related work and the selected, deferred, and excluded ledger.
- [Public Wiki](https://github.com/Nat-Sci/bounded-freedom/wiki): shorter navigable introduction.

Upstream work is credited and reviewed, never merged automatically. Stars acknowledge useful work; releases and scheduled reviews are the update signal.
