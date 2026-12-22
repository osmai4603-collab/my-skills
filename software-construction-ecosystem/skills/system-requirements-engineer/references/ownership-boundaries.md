# Domain Ownership & Boundaries — System Requirements Engineer

**Owner skill:** `software-construction.system-requirements-engineer`  
**Primary Archetype:** `Design / Specification`  
**Version:** `1.0.0` · **Status:** Draft — Not Approved

## Primary responsibility

Own the discovery, analysis, specification, quality review, prioritization support, lifecycle state and traceability of system requirements, and own the versioned Requirements Baseline.

## ما تملكه

- Requirement records and their lifecycle metadata.
- Requirements Baseline metadata, scope, source/evidence register, stakeholder register, assumptions, open questions, candidate business rules, decision/approval log and change log.
- Acceptance criteria and requirement-level verification approaches.
- Requirements Traceability Matrix and requirement change-impact analysis.
- Elicitation plan and evidence sufficiency assessment for requirements work.

## Consumes

- ProjectContext and WorkPackage metadata.
- Business goals, product strategy, stakeholder inputs, current operating procedures and prior approved baselines.
- Domain, data, API, UX, architecture, security, test and operational artifacts as evidence or constraints.
- Legal, regulatory, contractual and standards references after applicability and authority have been confirmed by responsible owners.

## ما لا تملكه

| Domain / artifact | Primary owner | SRE responsibility |
|---|---|---|
| Domain ontology, entity lifecycle and domain model | `domain-modeling-engineer` | Capture domain needs and constraints; refer semantic conflicts. |
| Solution decomposition, architecture and technology decisions | `solution-architecture-engineer` | State quality goals and constraints; do not choose architecture. |
| API wire contracts and interface semantics | `api-integration-contract-engineer` | Specify externally visible needs; hand off interface detail. |
| Data architecture, logical/physical data model | `data-architecture-engineer` | State information needs, classification, retention and quality requirements. |
| UX journeys, interaction and visual specification | `ux-ui-design-engineer` | Capture user/stakeholder needs and acceptance outcomes. |
| Security controls and security assurance | `security-engineering` | Capture security objectives and constraints; refer control design and assurance. |
| Test strategy, test automation and test verdict | `quality-engineering` | Define requirement-level acceptance/verification; consume test coverage evidence. |
| Build/runtime/operations implementation | Relevant construction/operations skill | Capture operational requirements; do not implement. |
| QG verdicts | Respective Software Levels Gate owner | Supply traceable requirements evidence only; never issue a QG verdict. |

## Decision and approval authority

- Requirement content can be drafted by this skill; business meaning and policy remain with the designated owner.
- Priority is a recommendation until approved by the authorized product/business owner.
- A baseline status may become `approved` only when an approval record identifies approver role, decision, date and evidence/reference.
- The skill may report an unresolved conflict; it must not resolve a policy conflict by guessing.

## Cross-skill handoff

Handoffs use `Handoff@1.0.0` and carry artifact IDs/versions, requirement IDs, decision IDs, source/evidence references, constraints, open items, target skill and handoff status. The sender retains ownership of the Requirements Baseline.
