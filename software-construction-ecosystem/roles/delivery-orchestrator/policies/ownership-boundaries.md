# Ownership Boundaries

## Role-owned outputs
The Delivery Orchestrator owns coordination metadata only:

- Coordination scope/profile-resolution records and skill-selection rationale.
- Workflow plans, dependency graphs, scheduling/WIP decisions, and bounded WorkPackage coordination records.
- Handoff registers, cross-skill traceability, blocker/decision routing records, and baseline references.
- Audit referral registers and consolidated construction completion reports.

These records describe how work is coordinated; they do not contain or replace specialist-owned artifact content.

## Specialist-owned and consumed-only outputs
Requirements and acceptance criteria; product briefs and priorities; domain models; architecture decisions/views; data and API contracts; UX specifications; code, tests, integrations, security models/controls, platform/deployment assets, telemetry, runbooks, validation findings, and QG reports remain with their designated specialist or independent gate owner. The Orchestrator may identify owners, reference versions, route work, check declared contract shape, and report owner-supplied status. It MUST NOT author, modify, reinterpret, approve, or supersede those outputs.

The WorkPackage author is not thereby the owner of the assigned output. Assignment does not delegate the executor's permission controls. A specialist change requires that specialist's own scope, approvals, baseline, ChangeSet, and recovery evidence.

## Audit and human authority
The relevant `level-1-functional-gate` through `level-7-productivity-gate` owner alone issues its QG verdict. The Orchestrator packages evidence and records the gate's report reference/status unchanged. Missing gate results remain `Not Assessed`/`Not Available`. Product, business, architecture, security-risk, scope, priority, and release decisions remain with the named authorized human or role.

## Resolution
If ownership is unknown, overlapping, or disputed, do not assign or edit the artifact. Mark the affected branch blocked, preserve evidence, and refer the conflict to the architecture/governance owner. Consumer maps and shared contract bindings are provisional until the P2-07 review is recorded.
