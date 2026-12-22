# Ownership Boundaries — solution-architecture-engineer

## ما تملكه

Architecture baseline/views, ADRs, QAS, component/data-boundary maps (architectural), architecture constraints, risk/trade-off register.

## Consumes

- `system-requirements-engineer`: approved/proposed requirements, RTM refs, constraints.
- `domain-modeling-engineer`: domain model, bounded contexts, ubiquitous language.
- ProjectContext / existing system evidence.

## Hands off to

- `data-architecture-engineer`: data ownership boundaries, consistency/transaction expectations, storage constraints.
- `api-integration-contract-engineer`: interface boundaries, interaction styles, compatibility constraints.
- `backend-construction-engineer` / `frontend-construction-engineer`: component responsibilities, constraints, ADR refs.
- `security-engineering`: security-relevant constraints/risks (SC-05 owned by QG-6/Security process).
- `platform-delivery-engineering` / `observability-operations-engineering`: deployment/operability constraints.
- `quality-engineering`: testability/NFR verification expectations.

## ما لا تملكه / must not do

- Requirements truth, domain semantics, physical schema, API field contracts, code, IaC, test verdicts, QG verdicts.
