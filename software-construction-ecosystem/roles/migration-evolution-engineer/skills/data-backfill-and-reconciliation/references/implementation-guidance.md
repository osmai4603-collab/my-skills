# Data Backfill and Reconciliation — Implementation Guidance

## Owner and source of truth
Owns sequencing and reconciliation specification only; no scripts, schema strategy, execution, or acceptance verdict.

Before work, verify: DataArchitectureArtifact@1.0.0; MigrationMappingRegister@1.0.0; BackendImplementation@1.0.0; RequirementsBaseline@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Trace invariants/source-of-truth/tolerances/classification to approved owners; specify partitions, checkpoints, duplicate handling and evidence (not executable transforms); define counts/checksums/semantic aggregates; route code to Backend and execution to Platform; set discrepancy thresholds/decision owner.

## Verification and failure handling
Criteria are measurable and owner-approved; no query/script/live mutation is implemented or run; mismatch thresholds precede planning completion. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
