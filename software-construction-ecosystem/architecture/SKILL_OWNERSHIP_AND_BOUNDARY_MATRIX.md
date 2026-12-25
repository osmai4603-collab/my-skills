# Skill Ownership & Boundary Matrix

**Document ID:** `SCE-OWN-001` · **Version:** `0.4.0` · **Status:** Proposed

## 1. Ownership principle

The build owner creates the artifact or executable implementation. The audit owner evaluates it independently under its own criteria. Shared subject matter does not imply shared ownership of the same output or verdict.

## 2. Construction ownership matrix

| Concern / Artifact | Primary build owner | Consumed by | Boundary / handoff |
|---|---|---|---|
| Requirement v2, RequirementsBaseline, acceptance criteria, RTM, evidence/decision/change registers | `software-construction.system-requirements-engineer` | all design/build skills; QG-1 | Requirements owner controls requirement meaning, priority recommendation and baseline lifecycle; QG-1 verdict remains independently owned. |
| Domain Model, glossary, bounded contexts, invariants | domain-modeling-engineer | solution/data/API/backend | Domain owner controls semantic meaning and business invariants. |
| Architecture views, ADRs, QAS, component boundaries | solution-architecture-engineer | all downstream skills; QG-2 | System-level decisions remain with architecture owner. |
| Conceptual/logical/physical data model | software-construction.data-architecture-engineer | Backend, integration, QG-2 | Data design owner; backend implements approved migrations and adapters. |
| Constraints, transaction model, indexing strategy, migration plan | software-construction.data-architecture-engineer | Backend, platform | Do not apply database changes; execution owner implements under approval. |
| OpenAPI/AsyncAPI, message schemas, error and compatibility contracts | software-construction.api-integration-contract-engineer | Backend, Frontend, integration | Contract owner; endpoint/client implementation cannot silently change it. |
| Backend handlers, application services, repositories, workers and backend tests | software-construction.backend-construction-engineer | Integration, Quality Engineering, QG-3 | Implements approved domain/data/API designs; no independent audit verdict. |
| Database migration code | software-construction.backend-construction-engineer (implementation) | Platform/data owner | Must trace to approved data migration design; production execution is separate authorization. |
| Frontend app shell, routes, pages, components, state and UI tests | software-construction.frontend-construction-engineer | Quality Engineering, QG-3 | Implements UX spec and API contract; no API/domain redesign. |
| User journeys, UX/UI specification, design tokens | software-construction.ux-ui-design-engineer | Frontend, QG-1 where applicable | Design authority; Frontend does not silently invent material UX decisions. |
| Cross-system adapters and E2E composition | software-construction.system-integration-engineer | Quality Engineering | Does not re-own internal backend/frontend component implementation. |
| Test strategy, fixtures and suites | software-construction.quality-engineering | Backend, Frontend, integration; QG-3 | Builds tests; QG-3 evaluates engineering quality. |
| Threat model and security controls | software-construction.security-engineering | Backend, Frontend, platform; QG-6 | Security Engineering designs/implements; QG-6 owns independent verdict. |
| Build/release/deploy/IaC artifacts | software-construction.platform-delivery-engineering | Observability, QG-4 | Deployment assets are built here; production action needs authorization. |
| Telemetry, SLO proposals, alerting, recovery/runbooks | software-construction.observability-operations-engineering | Platform, QG-5 | Produces operational evidence; QG-5 owns operational verdict. |
| Cross-cutting migration coordination artifacts (source inventory, source-target mapping register, compatibility window, cutover/rollback plan, reconciliation plan and Migration ChangeSet evidence) | `software-construction.role.migration-evolution-engineer` (role; `roles/migration-evolution-engineer/`, registered in `role-registry.json`, disabled by default). Legacy folder name `transformation-migration-engineer` is a historical alias retained for continuity. | Data Architecture, API Contract, Backend, Platform, QE, Security | Coordinates migration-specific artifacts and handoffs only. Data Architecture owns target data design; API Contract owns wire compatibility; Backend owns migration implementation code; Platform/authorized operator owns execution; no production action or QG verdict. |
| Workflow plans/runs, dependency graph, WorkPackage decomposition, scheduling metadata, handoff register and completion report | software-construction.software-construction-orchestrator | all participating skills | Coordination metadata only; no specialist artifact ownership, execution or QG verdicts. |

## 3. Exact audit routing

| Audit area | Gate owner | Build evidence producers | Boundary |
|---|---|---|---|
| Functional requirements | QG-1 `level-1-functional-gate` | Requirements, Domain Model, API contracts, UX artifacts and acceptance tests | Build skills do not issue QG-1 verdicts. |
| Architecture | QG-2 `level-2-architectural-gate` | Solution Architecture, Data Architecture, API contracts | QG-2 owns architectural findings; no duplicate build verdict. |
| Engineering | QG-3 `level-3-engineering-gate` | Backend, Frontend, System Integration, Quality Engineering | Build and test outcomes are evidence, not QG-3 verdict. |
| Technical delivery | QG-4 `level-4-technical-gate` | Platform Delivery, build artifacts, configuration and IaC | Only QG-4 owns technical readiness findings. |
| Operations | QG-5 `level-5-operational-gate` | Observability/Reliability, platform, runbooks and rollback tests | Only QG-5 owns operational readiness findings. |
| Security | QG-6 `level-6-security-gate` | Security Engineering and implementation teams | Security finding and waiver ownership remains with QG-6. |
| Productivity | QG-7 `level-7-productivity-gate` | Delivery data instrumentation and engineering analytics | QG-7 owns evaluation policy; raw activity metrics do not assess individuals. |

## 4. Critical overlap resolutions

1. Domain Model vs Data Model: Domain Modeling owns semantic concepts/invariants; Data Architecture owns persistence representation and DB-enforceable design choices.
2. Data Architecture vs Backend: Data Architecture specifies schema/migration strategy; Backend implements migration code and repositories. Neither executes production migrations by default.
3. API Contract vs Backend/Frontend: API Contract owns wire-level semantics and schemas; backend handlers and frontend clients implement against the versioned contract.
4. API Contract vs Data Model: API payload schemas are wire contracts, not copies of physical DB tables. Mapping is explicit and can be different.
5. UX/UI Design vs Frontend: UX/UI owns user journey and visual/interaction design; Frontend realizes them and reports missing/contradictory specifications.
6. Security Engineering vs Backend/Frontend: Security Engineering owns threat model and security-control design; implementation skills apply approved controls; QG-6 audits.
7. Quality Engineering vs QG-3: Quality Engineering creates test assets; QG-3 assesses engineering quality.
8. Orchestrator vs all skills: coordinator manages dependencies/status only; specialized artifacts retain specialist ownership.
9. Migration candidate vs specialist owners: candidate owns cross-cutting migration coordination artifacts only; Data Architecture, API Contract, Backend and Platform retain their respective target-design, wire-contract, implementation and execution responsibilities.

## 5. Relationship types

Use `Exclusive`, `Shared Context`, `Primary + Contributing`, `Referral`, `Gap` or `Duplicate`. Document owner, reason, handoff contract and duplicate-prevention rule for every non-exclusive relationship.

## 6. Release note

Canonical namespace IDs are used for new skills. The three initial pilot slugs retain their original identifiers for compatibility until a separately approved ID migration is performed.

## 0.3.0 — Additional overlap decisions

| Concern | Accountable owner | Contributor | Boundary decision | Escalation condition |
|---|---|---|---|---|
| UX/UI specification | UX/UI Design Engineer | Requirements, Domain Modeling, API Contract | UX specifies experience and states; frontend implements; audit independently evaluates. | Requirement or domain semantics conflict. |
| Frontend realization | Frontend Construction Engineer | UX/UI Design Engineer | Frontend owns implementation fidelity; UX owns design intent. | Design gap requires a product decision or scope change. |
| Cross-system adapters and flows | System Integration Engineer | Backend, API Contract, Data Architecture | Integration implements boundary wiring; contract owners retain schema/semantics. | Contract incompatibility or system-of-record conflict. |
| Test strategy and automation | Quality Engineering | All construction skills | QE owns test approach/assets; feature owners own product code. | Request to issue QG-3 verdict. |
| Security requirements and threat model | Security Engineering | Solution Architecture, Backend, Frontend, Platform | Security owns security design; implementers own ordinary feature implementation. | Risk acceptance, policy exception or QG-6 verdict. |
| CI/CD and infrastructure delivery | Platform Delivery Engineering | QE, Security, Backend, Frontend | Platform owns delivery automation; other owners define tests/policies/artifacts. | Production/destructive action lacks approval. |
| Telemetry and operational runbooks | Observability & Operations Engineering | Backend, Frontend, Integration, Platform | Observability owns telemetry/runbook assets; service owners approve SLOs and incident authority. | Production operation or QG-5 verdict requested. |

The canonical observability skill slug is `observability-operations-engineering`. `observability-reliability-engineering` is a superseded draft label, not an additional skill.

## 6. Orchestrator contract boundary

The Orchestrator owns coordination records only: `OrchestrationPlan`, `WorkflowRun`, dependency graph, skill selection record, handoff register and consolidated construction completion report. It may validate shared contract structure and readiness metadata, but semantic acceptance remains with the receiving specialist and artifact owner. A WorkflowRun status is not a QG verdict, release approval or production-readiness determination.


## 0.4.0 — Migration & Evolution boundary (role registered; runtime disabled by default)

The migration concern is now represented as the `software-construction.role.migration-evolution-engineer` role package (`roles/migration-evolution-engineer/`) and is listed in the role package; its capability remains unassessed until evaluation evidence is accepted. The legacy folder name `transformation-migration-engineer` remains only as a historical alias for continuity. Its cross-cutting ownership is limited to migration coordination artifacts and handoffs; it cannot supersede Data Architecture, API Contract, Backend, Platform or independent QG ownership, and no production action is permitted without separate authorization.
