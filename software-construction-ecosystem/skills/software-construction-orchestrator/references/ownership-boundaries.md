# Ownership Boundaries — Orchestrator

## Orchestrator-owned outputs

Workflow Plan, Workflow Run, dependency graph, skill selection record, coordination events, WorkPackage decomposition metadata, Handoff register, traceability index, blocker/decision register and construction completion report.

## Specialist-owned outputs

| Specialist | Owns | Orchestrator role |
|---|---|---|
| System Requirements | Requirements, acceptance criteria, RTM | Route and track |
| Domain Modeling | Domain model, glossary, invariants, context map | Route and track |
| Solution Architecture | Architecture views, ADRs, QAS, boundaries | Route and track |
| Data Architecture | Logical/physical data design, migration strategy | Route and track |
| API & Integration Contract | Wire contracts, message schemas, compatibility policy | Route and track |
| UX/UI Design | Journeys, interaction/UI specifications, design tokens | Route and track |
| Backend Construction | Backend implementation, migration code, backend tests | Route and track |
| Frontend Construction | UI implementation and UI tests | Route and track |
| System Integration | Cross-system adapters and E2E composition | Route and track |
| Quality Engineering | Test strategy, fixtures and test suites | Route and track |
| Security Engineering | Threat model and security-control design/implementation within scope | Route and track |
| Platform Delivery | Build/release/deployment/IaC artifacts | Route and track |
| Observability & Operations | Telemetry, SLI/SLO proposals, runbooks and operational evidence | Route and track |

## Audit ownership

| Gate | Independent owner | Orchestrator may do |
|---|---|---|
| QG-1 | `level-1-functional-gate` | Package requirements/UX/domain evidence and link verdict |
| QG-2 | `level-2-architectural-gate` | Package architecture/data/API evidence and link verdict |
| QG-3 | `level-3-engineering-gate` | Package code/test/integration evidence and link verdict |
| QG-4 | `level-4-technical-gate` | Package build/platform evidence and link verdict |
| QG-5 | `level-5-operational-gate` | Package observability/runbook evidence and link verdict |
| QG-6 | `level-6-security-gate` | Package threat/control evidence and link verdict |
| QG-7 | `level-7-productivity-gate` | Package delivery/DevEx evidence and link verdict |

The Orchestrator does not edit specialist outputs, approve specialist decisions, produce specialist findings, or issue QG verdicts. It may report a missing gate result as `Not Assessed`.
