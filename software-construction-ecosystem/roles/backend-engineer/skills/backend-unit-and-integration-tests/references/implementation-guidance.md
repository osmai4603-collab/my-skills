# Backend Unit and Integration Tests — Implementation Guidance

## Owner and source of truth
Owns backend-local tests/evidence; Quality Engineering owns strategy, QG-3 owns evaluation.

Before work, verify: BackendServiceImplementation@1.0.0; BackendPersistenceImplementation@1.0.0; BackendAsyncImplementation@1.0.0; APIContractArtifact@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Select unit/repository/handler boundaries; use deterministic synthetic fixtures; cover contract cases, invariants, transaction failures, authorization and async errors; record command, profile, versions, results and exclusions; route cross-component flows to Integration/QE.

## Verification and failure handling
Repeatable tests do not access live systems; failures/exclusions are preserved; test passes are evidence, not verdicts. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
