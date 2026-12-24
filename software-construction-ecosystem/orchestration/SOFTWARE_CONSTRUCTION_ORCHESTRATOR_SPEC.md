# Software Construction Orchestrator — Skill Specification

**Skill ID:** `software-construction.software-construction-orchestrator`  
**Version:** `0.1.0`  
**Status:** `Draft — Not Approved`  
**Primary Archetype:** `Orchestration / Workflow`  
**Evaluation:** `NOT ASSESSED`

The detailed skill entry point is [`../skills/software-construction-orchestrator/SKILL.md`](../skills/software-construction-orchestrator/SKILL.md). This document is the ecosystem-level summary and coordination contract.

## Primary responsibility

Coordinate multi-skill construction workflows: classify outcome, resolve context and Profiles, inventory artifacts, select minimum sufficient specialist skills, build dependency graphs, create WorkPackages, schedule safe execution waves, manage Handoffs, track run state, route evidence to independent QG owners, and report construction completion.

## Non-goals

- No specialist domain design or implementation.
- No ownership of specialist artifacts or authoritative decisions.
- No QG criteria, findings, verdicts, scores or release approval.
- No autonomous approval of business, architecture, security-risk or production decisions.
- The skill specification contains no scheduler service or execution runtime. Multi-step coordination is provided as workspace guidance in `.agent/rules/multi-step-delivery.md` and `.agent/workflows/multi-step-delivery.md`, using native Antigravity agent/workflow capabilities where available.

## Inputs

`ProjectContext`, user goal and authority, scope, workspace baseline, artifact inventory, trusted skill registry, skill and contract versions, Context Profiles and Profile Resolution Records, approval policy, WorkPackages, Handoffs, ValidationResults, ChangeSets and independent QG reports.

## Core workflow

1. Intake and authority classification.
2. Greenfield/Brownfield discovery and baseline.
3. Scope, exclusions and permission resolution.
4. Profile resolution and conflict detection.
5. Artifact inventory and ownership mapping.
6. Minimum sufficient skill selection.
7. Contract-derived dependency DAG and cycle detection.
8. WorkPackage decomposition and acceptance planning.
9. Safe topological scheduling and bounded dispatch.
10. Explicit Handoff acceptance/rejection/block handling.
11. Run monitoring, state separation, retries and recovery.
12. Evidence referral to independent QG owners.
13. Evidence-based construction completion report.

## Scheduling invariants

- No consumer dispatch before mandatory inputs are present, compatible and accepted.
- No dependency cycle is silently broken.
- Parallel work requires independent write sets and no unresolved shared decision/resource conflict.
- Security work is continuous where applicable.
- Specialist artifact ownership remains with the specialist.
- QG verdicts are copied only from the corresponding gate owner report.
- Implementation, verification, Handoff, workflow-run and QG statuses remain separate.
- High-impact, external, production, destructive and irreversible actions require action-specific authorization.

## Contracts

The Orchestrator reuses shared `ProjectContext`, `ContextProfile`, `ProfileResolutionRecord`, `WorkPackage`, `Handoff`, `ChangeSet v1.1.0`, `ValidationResult` and `ImplementationArtifact` contracts. It defines local contracts for `OrchestrationPlan`, `WorkflowRun` and `SkillRegistryEntry` under `skills/software-construction-orchestrator/contracts/`.

## Acceptance criteria

See `skills/software-construction-orchestrator/tests/acceptance-tests.md`. Critical criteria include correct skill ownership, dependency readiness, cycle detection, safe parallelism, explicit handoff resolution, permission containment, partial-failure transparency, QG independence and reproducible reporting.

## Delivery and verification state

The skill package and workspace orchestration guidance are present. The guidance does not itself execute schedules, persist run state, dispatch adapters or guarantee workspace isolation. Use the platform's native branch/workspace isolation only when it is available and verify the resulting work and handoffs. No operational approval or production readiness is implied. G4/G5/G6 remain pending. `SKL-STD-001 v1.2.0` remains `Proposed — For Adoption` pending formal governance approval.
