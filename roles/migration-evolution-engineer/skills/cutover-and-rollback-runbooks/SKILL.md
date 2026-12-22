---
name: cutover-and-rollback-runbooks
description: "Use when: cutover and rollback runbooks within Migration Evolution Engineer's authorized ownership and approved upstream contracts."
---

# Cutover and Rollback Runbooks

## Identity
- Skill ID: `software-construction.skill.cutover-and-rollback-runbooks` · Version: `1.0.0` · Status: `Draft — NOT ASSESSED`
- Role: `software-construction.role.migration-evolution-engineer` · Archetype: `Transformation / Migration`
- Standard: `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`

## Applicability
Use only for a bounded task with authorized scope, resolved context profiles, and upstream artifacts identified by ID/version/status.

## Non-goals
Do not change requirements, domain/data/architecture/API/UX decisions owned upstream; do not infer missing authority, approval, profile support, or successful verification. Do not perform production actions or issue QG verdicts.

## Responsibility and inputs
**Owned output:** `CutoverCoordinationPlan@1.0.0`. Owns plan/runbook coordination only. Platform/authorized operator executes; human authority approves.

**Consumes:** MigrationMappingRegister@1.0.0; DataArchitectureArtifact@1.0.0; BackendImplementation@1.0.0; SystemInventory@1.0.0. Reject malformed or incompatible artifacts; missing authority/evidence/profile means `blocked`.

## Procedure
1. Establish baseline, ownership, input versions, applicable profile, and path authorization.
2. Assemble preconditions, owners, freeze/coexistence window, dependency order and go/no-go owner; reference specialist-owned commands without inventing/executing; state stop/rollback/forward-recovery conditions; mark untested rollback NOT ASSESSED; cite real action-specific approvals.
3. Make the smallest reversible change in the declared role scope; preserve unrelated work and trace decisions.
4. Run bounded checks against input/output contracts and capture actual outcomes.
5. Record result, limitations, status, and handoff to the appropriate owner.

## Acceptance and evidence
- Steps identify authorized operator; no command is executed; irreversible effects and rollback limits precede decision.
- Record input/version provenance, scope, profile resolution, observed checks, limitations, and handoff state.
- Separate `Designed`, `Implemented`, `Tested`, and `Verified`; this skill cannot issue a QG verdict.

## Recovery and resources
Stop on ownership conflict, missing contract, unauthorized path, unsafe side effect, or absent approval. Preserve last known-good state and evidence; resume only after owner resolution.
- [Implementation guidance](references/implementation-guidance.md)
- [Work-product template](templates/work-product-template.yaml)
