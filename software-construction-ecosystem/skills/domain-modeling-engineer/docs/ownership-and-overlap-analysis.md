# Domain Ownership & Overlap Analysis

**Version:** 1.0.0 | **Status:** Draft for independent review

## Primary responsibility

Domain meaning, DDD strategic/tactical models and evidence traceability.

## Boundary matrix

| Area / output | Domain Modeling | Related skill | Relationship | Primary owner | Coordination |
|---|---|---|---|---|---|
| Business need, requirement quality | Contributing domain facts only | System Requirements Engineer | Primary + Contributing | System Requirements Engineer | Link domain evidence to requirement IDs |
| Ubiquitous Language, domain concepts | Owns | Solution Architecture | Shared Context | Domain Modeling | Architecture consumes semantic model |
| Bounded Context and Context Map | Owns semantic boundary proposal | Solution Architecture | Primary + Contributing | Domain Modeling for semantic model; Solution Architecture for system structure | Explicitly separate domain and deployment boundaries |
| Physical schema, indexes, persistence | Out of scope | Data Architecture Engineer | Referral | Data Architecture Engineer | Handoff concepts and invariants |
| API schemas and transport contracts | Domain meaning only | API Integration Contract Engineer | Referral | API Integration Contract Engineer | Handoff commands/events and semantic payload meaning |
| Security threats and controls | Record domain constraints only | Security Engineering | Referral | Security Engineering | Pass sensitive/high-risk domain constraints |
| Implementation | Out of scope | Backend/Frontend Construction | Referral | Relevant construction skill | Handoff approved model |
| Test strategy and quality verdict | Supply scenarios/expected domain behavior | Quality Engineering | Primary + Contributing | Quality Engineering | Domain expert validates expected business behavior |
| UX terminology and journeys | Domain semantics | UX/UI Design Engineer | Shared Context | Domain Modeling for terms; UX for interaction design | Shared glossary and journey review |
| Event transport/integration | Domain Event semantics only | System Integration Engineer | Referral | System Integration Engineer | Distinguish domain event from integration event |

## Overlap resolution

- A domain boundary is a semantic proposal; a module/service/deployment boundary is an architecture decision.
- Invariant meaning is owned here; implementation enforcement mechanism belongs to architecture/construction.
- Domain Event semantics are owned here; delivery, schema and broker behavior belong to API/integration.
- Domain acceptance behavior is described here; test execution and quality verdict belong to Quality Engineering.

## Known gaps

If no domain expert is available, record `Needs Domain Validation`. Do not transfer domain truth ownership to the model or technical team.
