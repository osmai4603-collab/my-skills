# End-to-End Flow Composition — Implementation Guidance

## Owner and source of truth
Owns cross-boundary composition only; backend/frontend internals stay with those owners.

Before work, verify: IntegrationTopology@1.0.0; BackendImplementation@1.0.0; FrontendImplementation@1.0.0; APIContractArtifact@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Read approved sequence and transaction/saga boundaries; wire existing interfaces with correlation/idempotency; delegate business behavior; define partial completion, compensation, duplicate and cancellation behavior; test success/failure journeys.

## Verification and failure handling
Matches approved topology; introduces no shared DB/state coupling; unknown workflow semantics go to owner. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
