---
name: research-software-lifecycle
description: Plan and verify research software baselines, capability increments, migrations and releases. Skip routine fixes with no lifecycle decision.
---

# Research software lifecycle

Treat research software as a living container for validated capabilities, not as a package created only after the research is finished. Start with the smallest useful frame, extend it one accepted increment at a time, and reshape the frame only through an explicit migration.

## Select the entry

- **init:** freeze the goal and create the smallest frame that can run and be checked.
- **extend:** add one research-driven capability without silently widening the product.
- **reshape:** migrate interfaces, modules, layout, execution structure, or shared infrastructure because the current frame no longer fits.
- **harden:** improve tests, reproducibility, documentation, recovery, security, or operations around already accepted capabilities.
- **audit/release:** assess an accepted baseline for internal reuse, public release, citation, FAIR, container, or HPC needs; external publication still requires authority.

Read [references/maturity-contract.md](references/maturity-contract.md) for the persistent container fields, baseline and increment states, migration checks, proportionate maturity requirements, and optional tool routes. Load the sections needed by the selected entry rather than treating every route as required work.

Read the shared [research-lineage contract](../cost-efficient-orchestration/research-lineage.md) only when the software implements retained methods or studies, produces identified runs or findings, or ships with a paper. Preserve the bounded links; do not make the software repository a second evidence database.

## Keep four decisions separate

1. **Purpose and reuse:** one analysis, internal reuse, or a maintained public product.
2. **Execution shape:** notebook or command, callable package or CLI, workflow or pipeline, container, or HPC system.
3. **Accepted baseline:** the capabilities, interfaces, identities, evidence, and known limits currently trusted.
4. **Next increment:** the one proposed change and the evidence required to accept it.

HPC or pipeline is an execution shape, not a higher maturity tier. Public release is a reuse and maintenance commitment, not a reason to add every possible tool.


## Workflow

1. Select one entry and state the concrete pressure that justifies it.
2. Locate the existing product or project contract. If none exists, record the minimum persistent fields in an existing project document or task record; do not create a document set merely to satisfy this Skill.
3. Freeze purpose and reuse, execution shape, current accepted baseline, scientific and software invariants, and the next increment.
4. For `extend` or `harden`, define one capability boundary, affected interfaces, acceptance evidence, lineage slice, compatibility expectation, and stop condition.
5. For `reshape`, freeze the old and proposed frame, migration reason, mapping, compatibility and rollback plan, and separate any scientific change into its own increment.
6. Choose an optional scaffold, workflow, data-version, article-build, packaging, container, or HPC tool only when a demonstrated need outweighs its adoption and maintenance cost.
7. Implement the smallest coherent change. Preserve the previous accepted baseline until the new increment passes its checks.
8. Verify the changed capability and relevant non-regression boundary in a clean or representative environment. A command succeeding is not scientific validation.
9. Mark the increment `accepted` only when its frozen evidence passes; otherwise retain the prior baseline and report `failed`, `blocked`, or `unverified` honestly.
10. Update the baseline, frame version when applicable, compatibility and provenance receipt, bounded research lineage, known limits, and next pressure.

## Required return

For a focused question, return the relevant finding, evidence and limits. For a full handoff include the following.

- selected entry and reason;
- purpose/reuse and execution-shape decisions;
- previous accepted baseline and proposed capability increment;
- increment state and acceptance or non-acceptance evidence;
- frame migration and compatibility evidence when `reshape` is used;
- optional tools considered, selected, deferred, or rejected, with the reason;
- implemented surface, intentionally omitted machinery, and bounded research lineage when relevant;
- remaining software, maintenance, operational, and scientific risks.

## Boundaries

- The Skill completes one increment; it does not declare the software permanently complete.
- Do not combine a frame migration with an unmarked scientific-method change.
- Do not accept a new baseline by overwriting or deleting the last known-good state.
- Do not turn every experiment script into a package or every repository into a platform.
- Do not introduce a scaffold, pipeline engine, data-version system, container, registry, DOI, or release process without a present need.
- Reproducible does not automatically mean maintainable, citable, FAIR, secure, scientifically valid, or HPC-ready.
- Project tests establish engineering behavior; they do not by themselves support a scientific claim.
- Implement mathematical, statistical, network, or objective behavior only
  from a frozen method contract. Lifecycle acceptance proves that the software
  increment preserves the declared interface and checks; it does not prove the
  underlying theorem, model validity, or clinical claim.
- Do not add hosted services, publish releases, or mutate external systems without the required authority.
- Do not create a second Chief, standing software crew, persistent agent runtime, or competing S0–S4 system.

[Routing](../cost-efficient-orchestration/SKILL.md) · [Usage after tools or workers](../cost-efficient-orchestration/resource-receipt.md) · [Method credits](../../../docs/ecosystem-and-credits.md#adoption-ledger-by-local-skill)
