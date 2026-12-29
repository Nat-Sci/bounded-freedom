# Host and model routing

> Archived routing policy. Model selection is paused. See [active research methods](../../../docs/skill-coordination.md).

Map portable contracts to real host controls; re-check availability, price, permissions, tool reliability, and context behavior on host changes. Contract controls ownership/permissions/independence; lane selects model/effort.

## Metadata and precedence

Preserve the active Chief, including a user-selected Astra/max. The worker matrix and escalation gates apply to new assignments. A CLI or desktop catalog establishes choices only on its own surface. It cannot establish a launch, runtime identity, permission, price or quality.

All four [role files](../../../install/codex-role-files.txt) omit model and effort. Bind both on launch. A stale profile can override the requested pair. Stop on observed mismatch and preserve the original plan. Use [runtime evidence](PAUSED.md#one-visible-start-receipt) and [freshness](operations-and-lifecycle.md#policy-freshness-and-usage-cohorts) separately.

## Single-Chief cross-entry

Continue in the current chat when the scope is agreed. A planning request alone gives no execution authority. Preserve human choices, scientific gates and useful context. A planner or a worker cannot replace the primary session.

Only an explicit request for a particular Chief binds that pair. On mismatch or unknown, pause the dependent work until the host selection can be verified. Start a new task only on explicit request with authorized model selection. Carry the minimum accepted context and stop competing execution. Never claim a switch from a prompt, profile edit or worker launch.

The `sol_entry` in [model-routing.json](model-routing.json) is an opt-in launcher. For a requested fresh Sol/max project task, identify the project and use host controls (`model: gpt-6.2-sol`, `thinking: max`). Report a missing control, mismatch or failed launch without blind retries.

Status uses this turn's probe and receipt. Thread history cannot establish current workers. Never start a worker or switch models for status.

For a human-initiated CLI entry, invoke `sh scripts/start-sol-chief.sh` relative to this Skill. With no arguments it starts a fresh interactive Sol/max session in the caller's directory. Optional `--handoff FILE` starts fresh `codex exec` with the brief on stdin. The `--ephemeral-read-only --handoff FILE` mode binds a read-only sandbox and `approval_policy="never"` at exec scope and emits JSON. Ephemeral runs lack the persisted thread row required by the runtime and permission probes. Handoffs must be regular, nonblank files of at most 16 KiB. The helper preserves host defaults in interactive and ordinary handoff modes and returns the host's exit status. Workers do not automatically launch it.

## Speed and cost provenance

Preserve the chosen service tier. For time-sensitive bounded work prefer medium when sufficient. Request Fast only when response time limits progress, the user has authorized higher usage and the host can bind it. Otherwise leave the default or choose Standard. Check current [pricing](https://learn.chatgpt.com/docs/pricing) when cost matters.

Keep planned, configured and observed speed separate. Use `unknown` when a launcher lacks evidence. Model and effort controls alone do not bind speed. See [speed](https://learn.chatgpt.com/docs/agent-configuration/speed) and [configuration](https://learn.chatgpt.com/docs/config-file/config-reference).

## Canonical task-kind matrix

[model-routing.json](model-routing.json) defines task and subtype → contract, lane and effort → ordered candidate models. Classify by bounded output. Apply this matrix only to delegated work.

| Role | Default | Select only for the stated work |
| --- | --- | --- |
| Scout | `inventory` Luna/low, `evidence-map` and `code-map` Luna/medium | `bounded-trace` follows a named path across stable interfaces on Terra/medium. Interacting code or `system-map` uses Sol/medium. For `bounded-synthesis` use Terra for supplied or visual material, Sol/medium for interdependent material and `mathematical-trace` (Sol/high) for coupled equations and code. Read only. |
| Coder | `code-edit` Terra/medium | `fixed-transform` and `straightforward` use Terra/medium with frozen behavior and a failing test. Interdependent or invariant-sensitive edits use Sol/medium. Choose `complex-algorithm` or `interacting-invariants` for coupled numerical, gradient or state constraints (Sol/high). |
| Builder | `coordinated-build` Sol/medium | `frozen-template` and `bounded-integration` use Terra/medium for exact mappings or wiring stable interfaces with a discriminating integration check. Interacting contracts (`cross-module`) or coupled recovery (`stateful-recovery`) require Sol/high. |
| Reviewer | `routine-review` for engineering, `consequential-review` for S3/S4. Both default to Sol/high | Choose [method or counterexample](quality.md) for a justified deep review in this same slot. Use `--subtype method` or `--subtype counterexample` with `--depth-approved` for current Sol/max. Never silently reduce depth. |

Sol/high review permits an explicit previous Sol/high or automatic fallback at that effort. Deep review requires current Sol/max. If escalation is warranted, request a separate consultation in the same Reviewer slot with the default subtype, `--frontier-approved` and `--review-shortfall`. Mixing a deep subtype with frontier flags fails closed.

For ordinary balanced and strong work, GPT-6.1 Sol is the automatic fallback when the current Sol pair is absent or explicitly blocked at the required effort. In mechanical and grounded work, the previous Sol generation is the last eligible substitute after the preferred capability choices.

Method stays separate. Unresolved design, science and specification conflicts return to Chief. Small diffs can still require consequential review.

### Resolve on the intended launch surface

From this Skill directory, run the [resolver](scripts/resolve-model-route.py) with Python 3.9 or newer. For an app worker, supply exact pairs that its launch controls advertise and can bind. For CLI, pass exact pairs or reuse an existing `codex debug models` JSON snapshot for that surface.

```sh
python3 scripts/resolve-model-route.py inventory --surface app-worker \
  --available gpt-6.1-terra/low gpt-6.2-sol/low
python3 scripts/resolve-model-route.py coordinated-build --surface cli \
  --cli-catalog cli-models.json
```

Use `--cli-catalog -` to read a snapshot from stdin. CLI catalog ingestion requires a `models` array and uses rows with `visibility: "list"`, a slug, and explicit `supported_reasoning_levels` efforts. Ignore hidden rows and unbindable entries. Reuse a snapshot for the applicable CLI context. The resolver reads local evidence and performs no model lookup. `--cli-catalog` and `--available` are mutually exclusive, and the app worker takes exact pairs from its own controls.

Omit the catalog argument when evidence is missing. An explicitly empty catalog is unavailable. Use `--exclude MODEL/EFFORT ...` for explicit applicable blocks, or omit blocked pairs when supplying exact pairs.

The JSON plan reports `role`, `task`, `subtype`, `lane`, `model`, `effort` and `fallback`. Selected implementation plans also report `implementation_loop` with `owner: selected_worker` and `return: compact_evidence`, separate from launch arguments. Rejected and frontier consultation plans omit it. Frontier consultations are strictly non-writing even when using a writer role slot. Luna and Astra never own writing loops. Check `evidence` (`supplied_exact_pairs`, `supplied_cli_catalog` or `missing`). A selected pair exits 0. Unknown or unavailable exits 1 with the reason. Preserve explicit choices via `--model` and `--effort`. A supported in-lane choice reports `explicit_model`. Return any conflict to Chief.

Raising effort or selecting a deep Sol review requires `--depth-approved`. Frontier requires `--frontier-approved` and, for Reviewer, `--review-shortfall`. These flags record Chief's prior decisions. Before launch, verify the planned exact pair, permissions and role with the actual controls.

## Worker launch

For native workers use the selected plan's `launch` arguments with one task name and bounded ticket. The host performs the launch after the [permission checks](#effective-read-only-permissions). Keep the actual worker receipt separate from this plan.

For an authorized fresh CLI Scout or Reviewer use [codex-worker.py](scripts/codex-worker.py) from the installed Skill. Preview the CLI catalog choice first when needed. Only `--run` executes a worker.

```sh
python3 scripts/codex-worker.py evidence-map
python3 scripts/codex-worker.py evidence-map --risk S1 --run < ticket.md
```

One ticket (up to 16 KiB) starts at most one read-only worker with approvals disabled. Its first action checks effective permissions and the runtime pair. The tool waits for one return, without retries. It rejects write roles and routine S3/S4 review. Use the native resolver for explicit overrides. Verify the [receipt](resource-receipt.md) before acceptance.

## Launch capability and quota evidence

Verify exact model AND effort controls, required permissions, and fork support for the selected pair before launch. Catalog/account presence without launch control is `unsupported`, not quota exhausted. Do not preflight a nonexistent candidate or poll merely at task start.

Use authoritative quota only for supported candidates; retain source/freshness, applicable windows, decision. Block only explicit applicable reached flags or numeric usage ≥100%; absent/incomplete/failed telemetry is `unknown`, not blocked. Unknown must not prevent otherwise supported selection. No reset redemption, capacity purchases, or monitoring without separate authorization.

[Lifecycle](operations-and-lifecycle.md#worker-lifecycle) owns replacement, terminal and side-effect checks. When a required writer is unavailable, return the code-work decision to Chief for an explicit exception. Continue authorized direct non-code work where independence is unnecessary. Preserve required review and never relabel another role or use prose as a model change. Optimize expected cost per accepted unit including context, handoff, rework and verification. Counts, unused quota and incomplete token counters prove neither savings nor global optimality.

## Effort and escalation

Select explicit effort after capable model:
- `low`: fixed fields/mechanical work with immediate checks.
- `medium`: ordinary bounded mapping, implementation, stable synthesis.
- `high`: justified interacting constraints, difficult diagnosis, consequential review.
- `xhigh`/`max`/`ultra`: explicit user choice or specifically demonstrated depth need, with model AND host support; not ordinary worker defaults or copied Chief settings. An active Chief keeps the selected settings.

Reserve `persistent` for an expressly requested, supported frontier pair with depth approval. It is never an automatic target. Check each exact effort on the selected launch surface. API effort names, including API max, do not establish desktop or CLI support. Never silently translate an effort.

Use the [decision gate](#capability-gates) for depth and frontier admission. File count, history length, novelty, unused quota, S level, or simple failure does not justify escalation. Re-evaluate stable next work down.

Preserve user-selected Chief settings. Skills and tables do not switch active Chief or implement hard scheduling. Use real authorized controls. Disclose explicitly excepted direct Chief code work as such.

## Codex launch adapters

Exactly four unpinned canonical profiles; no fixed counterparts/Routed aliases:

| Contract and profile | Required sandbox |
| --- | --- |
| Scout | read-only |
| Coder | workspace-write |
| Builder | workspace-write |
| Reviewer | read-only |

The [role manifest](../../../install/codex-role-files.txt) defines install/update/conflict/status inventory; outside files remain untouched. Terra/low is the defensive default for untyped calls only.

1. Freeze the [ticket](operations-and-lifecycle.md#freeze-and-budget).
2. Resolve the plan using [exact advertised pairs](#resolve-on-the-intended-launch-surface). Verify effective permission overrides and fork controls, then pass both actual launch arguments. Stale fixed profiles cannot honor conflicting values.
3. Enforce actual sandbox and ownership. Complete the [effective read-only permissions gate](#effective-read-only-permissions) before starting a native Scout or Reviewer. Full-history may forbid overrides. Use a supported compact fresh launch when needed.
4. Require startup contract/kind/profile, configured pair/source, runtime receipt or unknown. Stop on observed mismatch; do not rewrite the planned model/effort to fit it. A fresh declared route needs fresh work; mismatched attempts consume budget and fail original review. Unknown is not a verified match.
5. Absent controls are unsupported, distinct from quota. A separately justified supported pair still needs enforceable permissions and independence. Otherwise report the boundary. Return required code work to Chief for an explicit exception. No cheap untyped S3/S4 review or claimed live switch from source edits.

For Codex independent review, run [the runtime probe](scripts/codex-runtime-metadata.sh) with `--expect-pair MODEL/EFFORT` in the Reviewer's own context at startup, using the exact eligible launch pair. A zero exit and `pair_check=match` attest the invoking thread's pair. Mismatch or unknown evidence leaves the independent review gate unsatisfied. Chief ties the receipt to the observed launch and uses it once at acceptance. Parent or historical child summaries cannot stand in for the invoking Reviewer. Policy freshness, permissions, and the applicable review floor remain separate checks.

Model/effort/permission/ownership changes need supported controls or fitting declared same-role replacement within budget, not follow-up prose. Generic unpinned/default agents qualify only with enforced boundary and explicit pair.

### Effective read-only permissions

On current Codex, native children inherit the parent's effective filesystem permissions. The Scout and Reviewer role files declare `sandbox_mode = "read-only"` to record the contract. The role declaration does not enforce the sandbox.

**Before native launch**, Chief runs `python3 scripts/codex-readonly-preflight.py` from this Skill directory in the invoking parent context. Add `--expect-approval never` when the workflow requires approvals disabled and put that requirement in the ticket. Launch only on a zero exit and `status=pass`. **At startup**, the Scout or Reviewer checks the same helper in its own context, with the same approval requirement, before reading task inputs. A blocked, missing or unavailable check means stop and return the compact result to Chief. A parent receipt covers only the parent. Keep the runtime pair and policy freshness checks separate.

If the parent cannot pass, use the separately bound [CLI launcher](#worker-launch) when authorized. For a previously launched CLI worker, bind `-c 'approval_policy="never"'` on `codex exec resume` with the same read-only sandbox, exact pair and new startup checks. Collect its new turn separately.

The helper evaluates persisted permission evidence for the invoking thread's filesystem sandbox. It selects the highest numeric state generation and stops if its evidence is unavailable. Its read-only database access requires the Unix SQLite VFS. A WAL-mode database with unavailable sidecars or a root process inspecting WAL state fails closed. App and connector tools have their own permission controls.

### Fast-code gate

Coder owns frozen narrow edit-test-repair with stable interface/checks, observable failure, no unresolved science/architecture. Builder owns coupled integration; code mapping stays Scout. [Implementation rules](hierarchical-routing.md#balanced-gate-and-direct-work) own offload, exceptions, and repair.

## A named role is visible but cannot start

An advertised profile is not a launch receipt. For unavailable-agent errors distinguish rejection from unknown/running child; no unchanged blind retry or timeout replacement. Codex may display symlinked TOMLs yet require secure-readable regular files: use managed copies, never disable safe loading. Skill links differ.

If repair is out of scope, a supported unpinned fallback must retain frozen ownership, explicit pair, permissions, independence and remaining same-role budget. Otherwise report unmet control and review gates. Return required code work to Chief for an explicit exception.

Separate installation, successful child start, configured/observed pair match. Verify changed adapters on the next suitable real unit outside this source repository (local profiles may mask broken installation), without artificial allowance use. Partial linked-Skill updates without refreshed profiles are not complete deployment. See [installer](../../../scripts/install-global.sh).

## Capability gates

After freezing the unit and checking inputs, apply these in order:

1. Run a known cheap check first if it decides the issue. Missing evidence or permissions, an ordinary defect, or broken control calls for gathering or repair; a human-owned choice goes to the human. Do not escalate around the gap.
2. Route separable pieces to lower capable bounded units, even when numerous; consider only the inseparable residual. Keep the existing roles, permissions, writer and budget.
3. Deep reasoning means coherent assumptions need more reasoning within the same well-defined unit; it is distinct from the verified joint contradiction in step 4. For demonstrated depth use supported Terra/max for a suitable scoped unit or Sol/max for interdependent reasoning, within the fitting role. Explicit user requests may select supported max for a unit; do not exhaust a trial ladder. Starting matrix pairs still fit ordinary work.
4. For a new Astra worker, admission requires documented, verified constraints from different tools or domains that are inseparable, plus a concrete integration contradiction or failed end-to-end check/counterexample, one bounded question, and a discriminating check and stop. Existing Sol/max Chief evidence or verified comparable Sol evidence at intake can qualify without a duplicate worker or trial launch. Reviewer additionally requires a documented independent Sol coherence shortfall at high or above.

For one admitted frontier consultation, use an existing role and the first available Astra/medium in the matrix (6.3, then 6.2, then 6). Report a fallback. Require separate justification for more depth. Return the question, checked constraints, counterexample, discriminating check and conclusion to the original Chief. Preserve independence, scope and budget. An active Astra Chief handles its own decisions without a trial worker.

Sol/medium is balanced; justified Sol/high is strong. Before non-review strong or frontier execution apply the [balanced gate](hierarchical-routing.md#balanced-gate-and-direct-work) to eligible work, without mandatory trial launches. S3/S4 retain review/human gates and do not themselves select Astra.

## Frontier boundary

Frontier is not a fifth contract and expands no scope, authority, permissions, roster, assurance, or acceptance. Apply the [decision gate](#capability-gates). Reviewer defaults to Sol/high and remains independent, no `AstraReviewer` role. Astra Chief self-review is not independent; S3/S4 review and S4 human acceptance remain required.

[Calibration](hierarchical-routing.md#calibration) is optional.

## Other hosts

Map lanes to least costly capable fast/balanced/strong models and distinct verified frontier only if available. Test new pairs with one bounded read and one reversible edit; API compatibility is not scientific reliability.
