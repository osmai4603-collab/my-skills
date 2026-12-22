# Cutover and Rollback Runbooks — Implementation Guidance

## Owner and source of truth
Owns plan/runbook coordination only. Platform/authorized operator executes; human authority approves.

Before work, verify: MigrationMappingRegister@1.0.0; DataArchitectureArtifact@1.0.0; BackendImplementation@1.0.0; SystemInventory@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Assemble preconditions, owners, freeze/coexistence window, dependency order and go/no-go owner; reference specialist-owned commands without inventing/executing; state stop/rollback/forward-recovery conditions; mark untested rollback NOT ASSESSED; cite real action-specific approvals.

## Verification and failure handling
Steps identify authorized operator; no command is executed; irreversible effects and rollback limits precede decision. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
