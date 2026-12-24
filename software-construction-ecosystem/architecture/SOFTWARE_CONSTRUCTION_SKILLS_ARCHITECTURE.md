# Software Construction Skills Architecture

**Document ID:** `SCE-ARCH-001` · **Version:** `0.5.0` · **Status:** `Proposed — Architecture Baseline`

## 1. Purpose and governing baseline

This document defines a multi-skill system for turning product needs into software artifacts and working applications. It uses `SKL-STD-001 v1.2.0` as a Published Engineering Reference; this does not claim formal conformance or operational validation. This architecture does not claim formal conformance or operational validation.

## 2. Architectural principles

1. Artifact-oriented delivery: units of progress are versioned artifacts, not conversational completion claims.
2. Single primary owner per artifact type and authoritative decision.
3. Contract-first handoffs with stable identifiers and independent contract versions.
4. Context and workspace baseline before mutation.
5. Plan before high-impact execution; least privilege and approval boundaries.
6. Design owns specifications; Construction owns executable implementation; Audit owns independent verdicts.
7. `Implemented` is not `Verified`.
8. Traceability from requirement to design, artifact, change, test and validation.
9. Composable Profiles with explicit conflict resolution.
10. Existing user changes and brownfield state must be preserved.
11. Audit independence: builders provide evidence, they do not issue QG verdicts.
12. No capability is proven by documentation alone.

## 3. Skill inventory and ownership

| Skill ID | Skill slug | Primary Archetype | Secondary Archetype | Primary responsibility | Owned artifacts |
|---|---|---|---|---|---|
| `software-construction.system-requirements-engineer` | system-requirements-engineer | Design / Specification | — | Requirements discovery, analysis, baselining and lifecycle governance | Requirement v2, RequirementsBaseline, acceptance criteria, RTM, decision/evidence/change registers |
| `domain-modeling-engineer` (legacy slug ID) | domain-modeling-engineer | Design / Specification | — | Domain semantics and boundaries | Domain model, glossary, context map, domain rules |
| `solution-architecture-engineer` (legacy slug ID) | solution-architecture-engineer | Design / Specification | — | System-level architecture decisions | Architecture views, ADR, QAS, component boundaries |
| `software-construction.data-architecture-engineer` | data-architecture-engineer | Design / Specification | — | Persistence and data architecture | Data models, integrity/transaction design, migration strategy |
| `software-construction.api-integration-contract-engineer` | api-integration-contract-engineer | Design / Specification | Authoring / Generation (contract artifacts only) | Wire-level API and event contracts | OpenAPI/AsyncAPI, schemas, errors, compatibility policy |
| `software-construction.backend-construction-engineer` | backend-construction-engineer | Construction / Implementation | — | Executable backend implementation | Backend code, migrations implementation, workers, backend tests |
| `software-construction.frontend-construction-engineer` | frontend-construction-engineer | Construction / Implementation | — | Executable frontend implementation | App shell, screens, components, routes, state, UI tests |
| `software-construction.ux-ui-design-engineer` | ux-ui-design-engineer | Design / Specification | — | Experience and visual interaction design | Journeys, UX/UI specification, design system assets |
| `software-construction.system-integration-engineer` | system-integration-engineer | Construction / Implementation | — | Cross-system and end-to-end integration | Integration adapters/flows and E2E wiring |
| `software-construction.quality-engineering` | quality-engineering | Construction / Implementation | Design / Specification | Build and maintain test assets; own test strategy as a secondary design output | Test suites, fixtures, test data, CI test jobs, test strategy |
| `software-construction.security-engineering` | security-engineering | Design / Specification | Construction / Implementation | Own security design and coordinate approved security-control implementation | Threat model, security requirements, control specifications and implemented controls |
| `software-construction.platform-delivery-engineering` | platform-delivery-engineering | Construction / Implementation | — | Build, package, deploy and IaC assets | Pipelines, containers, IaC, deployment artifacts |
| `software-construction.observability-operations-engineering` | observability-operations-engineering | Construction / Implementation | Design / Specification | Build telemetry and reliability assets, including design specifications | Instrumentation, alert rules, SLO specifications, runbooks and recovery assets |
| `software-construction.software-construction-orchestrator` | software-construction-orchestrator | Orchestration / Workflow | — | Workflow coordination only | OrchestrationPlan, WorkflowRun, dependency graph, WorkPackages, handoff register, completion report |
| `software-construction.transformation-migration-engineer` (candidate only) | transformation-migration-engineer | Transformation / Migration | Construction / Implementation (bounded) | Cross-cutting migration plan, source-to-target mapping, compatibility/cutover/rollback plan and reconciliation evidence; not production execution | Candidate MigrationPlan/Mapping/Runbook and handoff evidence; Data Architecture owns target data design, API Contract owns wire compatibility, Backend owns migration code and Platform owns controlled deployment |

The inventory is a target map, not a claim that every listed skill has been built or evaluated. The three original pilot skills are preserved and are out of scope for the current expansion task.

## 4. Added skill boundaries

### 4.1 Data Architecture Engineer

Designs conceptual/logical/physical data representations, data ownership/system of record, integrity constraints, transaction/consistency boundaries, indexing rationale, lifecycle/retention and migration strategy. It does not implement or execute migrations.

### 4.2 API & Integration Contract Engineer

Owns HTTP, asynchronous messaging, webhook and other declared wire contracts, their schemas, error models, security declarations, versioning and compatibility policy. It does not implement handlers or choose security architecture.

### 4.3 Backend Construction Engineer

Implements server-side code, use-case orchestration, handlers, persistence adapters, approved migrations, workers and backend tests. It consumes but does not redefine API/data/domain designs.

### 4.4 Frontend Construction Engineer

Implements frontend application shell, routes, screens, components, state, API client integration, interaction states, responsive/adaptive behavior and UI tests. It consumes UX specifications and API contracts but does not own UX strategy or backend enforcement.

### 4.5 UX/UI Design Engineer

Owns experience specifications: journeys, task flows, information architecture, interaction/state matrices, visual system and design tokens, responsive behavior, accessibility-by-design and implementation handoff. It consumes requirements/domain/API context and does not implement frontend code or issue independent usability/accessibility audit verdicts.

### 4.6 System Integration Engineer

Implements adapters, connectors, protocol bridges, event/message flows and cross-boundary workflows. It owns integration-specific implementation and validation, not the underlying domain/API/data contract or the shared test strategy.

### 4.7 Quality Engineering

Owns construction-side test strategy (secondary Design output), test architecture, automation, fixtures, test data and test pipeline stages. It does not own product implementation or issue QG-3 independent engineering-audit verdicts.

### 4.8 Security Engineering

Owns threat modeling, security requirements and control design; may implement explicitly authorized security controls as a bounded secondary Construction activity. It does not issue QG-6 security verdicts or perform unbounded offensive testing.

### 4.9 Platform Delivery Engineering

Builds CI/CD, packaging, container, infrastructure-as-code, artifact provenance, environment promotion and release recovery assets. Production deployment and destructive infrastructure changes require exact approval. It does not own QG-4 verdicts.

### 4.10 Observability & Operations Engineering

Builds telemetry instrumentation, SLI/SLO definitions, dashboards, alerts, runbooks and controlled recovery evidence. It does not assume production on-call authority or issue QG-5 verdicts. The prior draft candidate slug `observability-reliability-engineering` is superseded by the canonical skill ID `software-construction.observability-operations-engineering`; no separate skill is created for the former name.

### 4.11 Transformation & Migration candidate boundary

`transformation-migration-engineer` is present as an unregistered candidate skeleton and is not counted among the 13 baseline specialists. Its bounded responsibility is cross-cutting coordination of a migration work package: source inventory, mapping register, compatibility window, runbook structure, reconciliation plan and cutover/rollback evidence. It does not become the authority for the target data model, API wire semantics, migration implementation code, deployment execution, production approval or any independent quality-gate verdict.

| Concern | Accountable owner | Migration candidate role |
|---|---|---|
| Domain meaning and invariants | Domain Modeling / Requirements | Consume baselined definitions; flag mapping ambiguity |
| Target schema and data architecture | Data Architecture | Consume target design; coordinate source-to-target migration artifacts |
| API/event compatibility | API Contract | Consume approved compatibility rules; track migration window and consumer transition |
| Migration code and tests | Backend Construction | Define required behavior and evidence; do not own code implementation |
| Deployment, cutover execution and rollback action | Platform Delivery / authorized operator | Prepare runbook and validation gates; never execute production action without separate approval |
| Reconciliation and verification assets | Quality Engineering with domain/data owners | Propose checks and trace evidence; independent owners review results |
| Independent QG verdict | Relevant quality-gate owner | No verdict ownership |

The candidate remains unregistered until its package, contracts, handoffs, scenario tests and independent evaluation are complete. This section does not authorize operational use.

## 5. Dependency graph

```mermaid
flowchart TD
  subgraph CONTROL["طبقة التحكم / Control Plane"]
    ORCH[Orchestrator
Workflow Coordination]
  end

  subgraph DAG["سلسلة قيمة بناء البرمجيات / Software Construction DAG"]
    REQ[Requirements] --> DOM[Domain Modeling]
    REQ --> ARC[Solution Architecture]
    DOM --> ARC
    ARC --> DA[Data Architecture]
    DOM --> DA
    ARC --> API[API Contracts]
    DOM --> API
    REQ --> API
    REQ --> UX[UX/UI Design]
    DOM --> UX
    ARC --> UX
    UX --> FE[Frontend Construction]
    API --> FE
    ARC --> FE
    API --> BE[Backend Construction]
    DA --> BE
    DOM --> BE
    ARC --> BE
    REQ --> BE
    BE --> INT[System Integration]
    FE --> INT
    API --> INT
    BE --> QE[Quality Engineering]
    FE --> QE
    INT --> QE
    BE --> DEL[Platform Delivery]
    FE --> DEL
    QE --> DEL
    BE --> OBS[Observability & Operations]
    DEL --> OBS
  end

  SEC[Security Engineering
Cross-cutting Constraint] -. governs .-> REQ
  SEC -. governs .-> DOM
  SEC -. governs .-> ARC
  SEC -. governs .-> DA
  SEC -. governs .-> API
  SEC -. governs .-> UX
  SEC -. governs .-> BE
  SEC -. governs .-> FE
  SEC -. governs .-> INT
  SEC -. governs .-> QE
  SEC -. governs .-> DEL
  SEC -. governs .-> OBS

  ORCH -. schedules/coordinates .-> REQ
  ORCH -. schedules/coordinates .-> DOM
  ORCH -. schedules/coordinates .-> ARC
  ORCH -. schedules/coordinates .-> DA
  ORCH -. schedules/coordinates .-> API
  ORCH -. schedules/coordinates .-> UX
  ORCH -. schedules/coordinates .-> BE
  ORCH -. schedules/coordinates .-> FE
  ORCH -. schedules/coordinates .-> INT
  ORCH -. schedules/coordinates .-> QE
  ORCH -. schedules/coordinates .-> DEL
  ORCH -. schedules/coordinates .-> OBS
  ORCH -. schedules/coordinates .-> SEC
```

> **قراءة الرسم (INT-04/INT-05):** `Orchestrator` طبقة تحكم/تنسيق فوق DAG (لا يملك مخرجات تخصصية ولا يحقق بوابات QG). `Security Engineering` ضابط عابر (`cross-cutting`) يفرض قيوداً وأدلة على جميع المراحل؛ الأسهم المتقطعة تمثل الحوكمة/القيد لا تبعية تسليم artifact أحادية.

The graph represents dependencies, not a mandatory serial process. Independent design tasks may run in parallel after their inputs are stable. Any changed upstream artifact invalidates dependent outputs according to traceability and workflow policy.

## 6. Artifact and integration contracts

Shared contracts are defined in `contracts/` and validated with JSON Schema Draft 2020-12. Current contract families include Requirement, DesignArtifact, ArchitectureDecision, DataArchitectureArtifact, APIContractArtifact, ImplementationArtifact, ChangeSet, ValidationResult, Handoff and ProfileResolutionRecord.

Change Set v1.1.0 is used by new construction skills to record baseline, planned and actual changes, approvals, recovery and separate implementation/verification states. Existing v1.0.0 is retained for legacy pilot compatibility.

## 7. Profiles

Profiles are independent dimensions, including:

- Product/workload: `software-construction.product-workload-api-service`, `software-construction.product-workload-web-application`, `software-construction.product-workload-mobile-application`, `software-construction.product-workload-data-pipeline`, `software-construction.product-workload-erp`, `software-construction.product-workload-e-commerce`.
- Technology: `software-construction.technology-go-backend`, `software-construction.technology-postgresql`, `software-construction.technology-flutter-dart`, `software-construction.technology-react-typescript`, and project-specific alternatives.
- Architecture: `software-construction.architecture-modular-monolith`, `software-construction.architecture-service-based`, `software-construction.architecture-event-driven`, `software-construction.architecture-layered`.
- Environment: `software-construction.environment-local-dev`, `software-construction.environment-ci-cd`, `software-construction.environment-staging`, `software-construction.environment-production-readonly`, `software-construction.environment-air-gapped`.
- Assurance/regulation and scale/constraints.

A profile name is not evidence of support. Every skill must document profile compatibility, composition and conflicts, and operationally validate supported profiles before claiming support.

## 8. Modes of use

- `Greenfield`: build new system from approved inputs.
- `Brownfield Evolution`: modify an existing system with baseline discovery and change safety.
- `Targeted Change`: implement bounded work package without redesigning unrelated areas.

## 9. Orchestration layer

`software-construction.software-construction-orchestrator` is a separate `Orchestration / Workflow` layer. It owns workflow plans/runs, dependency graphs, WorkPackage decomposition, scheduling metadata, handoff registers and completion reports only. It does not own specialist artifacts, perform specialist implementation, approve decisions, or issue QG verdicts. Its skill specification is in `skills/software-construction-orchestrator/`. In v2.4.0 it uses the Editor-Native model: the host editor agent reads and applies skill instructions, while coordination state is persisted in workspace records. No standalone Runtime or HTTP adapter dispatch is part of the ecosystem.

## 10. Quality and audit boundary

Construction skills produce artifacts, Change Sets, ValidationResults and evidence. The `software-levels` seven gates remain the independent owners of audit criteria and verdicts. No construction skill may issue `QG PASS`, duplicate audit findings or alter shared audit contracts. See `integration/software-levels/QUALITY_GATES_INTEGRATION.md`.

## 11. Release and governance status

Ecosystem version `2.4.0` remains a functional-upgrade draft and is not independently approved. The inventory is 13 baseline specialist packages, one separate Orchestrator skill, and one unregistered Transformation & Migration candidate skeleton. The former Go Runtime is removed from the v2.4.0 package; it is not replaced by another execution service. All baseline skills retain their declared lifecycle/evaluation states; no skill capability or Profile support is approved by this architecture document. The 126 Gold cases and prior Adapter-based records are historical qualification assets. Editor-native skill execution and real-project behavior evaluations remain unassessed until run in supported host editors with captured evidence and independent review. All 110 Profiles require owner review. `SKL-STD-001 v1.2.0` is a Published Engineering Reference only, as defined by `governance/STANDARD-REFERENCE-POLICY.md`; it is not an approval gate.


## v2.4.0 functional model

Project intake produces `ProjectDiscoveryRecord@1.0.0`; Solution Architecture derives `SolutionCapabilityMap@1.0.0`; Quality Engineering maintains `FunctionalTraceabilityMatrix@1.0.0`; the Orchestrator records progress in `EditorWorkflowLedger@1.0.0`. The project nature determines the solution, not a preselected technology stack.
