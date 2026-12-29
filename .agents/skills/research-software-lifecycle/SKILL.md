---
name: research-software-lifecycle
description: Locate and reuse research assets, track experiment decisions or change a research software baseline (科研资产检索、实验复用、实验决策、科研软件、迁移与发布). Skip isolated routine fixes.
---

# Research software lifecycle

For prior work or experiment decisions, follow [find, compare and record](references/experiment-decisions.md). Return the source, reuse decision and remaining gap. Stop there unless a software change is requested.

## Software changes

1. Select init, extend, reshape, harden or audit/release. Identify the intended users, reuse boundary, execution environment, current accepted baseline and next capability. Use the existing project record.
2. Freeze scope, interfaces, scientific invariants, permissions, failure case, checks and stop conditions. Use the relevant [maturity contract](references/maturity-contract.md) sections. For migration, map old to new and plan recovery before changes.
3. Reuse existing code, tests and versioned artifacts. Add only the missing capability. Separate changes in scientific assumptions for explicit review. Implement mathematics against an accepted specification.
4. Test the actual entry point, a non-regression boundary and, for risky changes, failure and recovery. Preserve the previous baseline on failure, missing evidence or blocked work. Record the new version, compatibility, reproducible evidence and limits only after acceptance.

Report the change, checks and residual uncertainty. Passing software tests establishes engineering behavior only. External services, publication and irreversible changes require authority.
