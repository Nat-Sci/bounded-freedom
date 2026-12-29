---
name: scientific-data-quality
description: Audit research data, schemas, missingness, exclusions, leakage, splits and lineage (科研数据质量、数据检查、数据泄漏、数据划分). Leave inference and clinical interpretation to their owners.
---

# Scientific data quality

Work read-only by default. Select intake, schema, quality, exclusions, leakage or lineage. Use the relevant [data contract](references/data-quality-contract.md) sections. For scan identity, acquisition or spatial provenance see [neuroimaging checks](references/neuroimaging.md#data-and-provenance).

1. Freeze the purpose, population, snapshot, observation unit, time and independence unit. Reuse verified checks only for matching inputs, transformations, rules and purpose. Preserve source identities and accepted mathematical definitions.
2. Establish keys, units, domains, sentinels, timing and thresholds from project authority. Mark unknowns. Compare aggregate counts, missingness, duplicates, ranges, referential integrity and exclusions across stages. Keep observations separate from decisions.
3. Trace ordered transformations to inputs, parameters, code, before/after counts, reasons and reversible mappings. Never mutate or exclude records without explicit rules and authority.
4. Check repeated subjects, families, sites, devices, temporal order and augmentation across splits. Verify learned transformations fit training data only. Never select preprocessing, features, thresholds or stopping points on test outcomes.

Return applicable contract, QC findings (`pass`, `warning`, `fail`, `unknown`), exclusion ledger, leakage checks, provenance and remaining limits. Report aggregates only. Preserve privacy. Passing QC cannot certify independence or a scientific claim.
