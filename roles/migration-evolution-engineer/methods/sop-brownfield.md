# Brownfield SOP — Migration Evolution Engineer

## Purpose and applicability
Discover existing source, contracts, dependencies, profiles, owners, tests and baseline. Preserve unrelated changes and behavior. Inputs: SystemInventory@1.0.0; DataArchitectureArtifact@1.0.0; APIContractArtifact@1.0.0; RequirementsBaseline@1.0.0; BackendImplementation@1.0.0.

## Inputs
- Approved work request, acceptance criteria, scope and baseline
- Contract IDs/versions, ownership, applicable profiles and dependencies
- Required approvals, acceptance checks, and recovery boundary

## Procedure
1. Verify scope, authority, profile resolution, versions, owners, and current workspace baseline.
2. Record assumptions, dependencies, invariants, planned outputs, primary owners, and recovery points.
3. Decompose work into ordered bounded batches; identify interfaces and negative cases.
4. Work only in planning/runbook/specification/handoff records in ['migration/plans/**', 'migration/runbooks/**', 'migration/reconciliation-specs/**', 'migration/handoffs/**']; API/data and other specialist artifacts remain upstream-owned. No executable migration artifact or production action is in scope.
5. Run authorized checks; record actual changes, failures, exclusions and evidence.

## Quality and acceptance checks
- Requirements and design decisions trace to owner and version; unknown is not treated as absent.
- No action or artifact exceeds `ROLE.yaml`; tests are evidence, not a gate verdict.
- Changed and unchanged contracts, behavior, owners, and limitations are explicit.

## Completion, recovery, and handoff
Completion requires scoped artifacts, checks, limitations, and explicit handoff status. Recover only through an approved reversible path. Use `contracts/handoffs.md`; preserve evidence for rejected/blocked transfers.
