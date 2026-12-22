# Execution Workflow — solution-architecture-engineer

## Phase A — Frame

- Confirm task, scope, lifecycle mode, authority, constraints.
- Output: scope statement, assumptions/gaps register.

## Phase B — Inputs & Profiles

- Load requirements, domain model, ProjectContext, existing ADRs/evidence.
- Resolve Context Profiles (`references/context-profiles.md`); emit ProfileResolutionRecord.
- Stop affected decision on unresolved conflict.

## Phase C — Drivers

- Extract ASRs (architecturally significant requirements), NFRs, constraints.
- Prioritize quality attributes with stakeholders/authority refs.

## Phase D — Design

- Produce Context/Container/Component views (fit-for-purpose).
- Define component responsibilities, interfaces (architectural level), dependencies.
- Define data ownership/consistency boundaries (no physical schema).

## Phase E — Decisions & QAS

- Write ADRs (ARC-03) for significant decisions.
- Write QAS (ARC-04) for critical quality attributes.
- Record trade-offs and rejected alternatives.

## Phase F — Cross-cutting, Risk, Evolution

- Specify cross-cutting constraints (security, observability, resilience, config).
- For brownfield: impact, compatibility, migration/strangler, rollback.
- Record risks/open questions.

## Phase G — Verify & Handoff

- Traceability check (ARC-01).
- Validate contracts/IDs.
- Emit Handoff + ValidationResult + ChangeSet (if change).
