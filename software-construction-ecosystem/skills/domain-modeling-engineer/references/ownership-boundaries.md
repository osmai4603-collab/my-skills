# Ownership Boundaries — domain-modeling-engineer

## Owns

Domain model package, ubiquitous language/glossary, subdomain classification, bounded contexts and context map, event-storming outputs, entities/value objects/aggregates/invariants, domain lifecycle/state transitions, domain decisions/assumptions/conflicts register, and domain handoff package.

## Consumes

- `system-requirements-engineer`: approved/proposed requirements baseline, RTM refs, constraints, acceptance intent.
- ProjectContext / existing system and process evidence.
- Authorized domain-owner confirmations and validated domain sources (per `source-register.md`).

## Hands off to

- `solution-architecture-engineer`: bounded contexts, context relationships, domain constraints, invariants, and architectural drivers derived from domain semantics.
- `data-architecture-engineer`: domain entities/value objects/aggregates, invariants, lifecycle rules, and ownership boundaries that constrain data design.
- `api-integration-contract-engineer`: ubiquitous language, command/event/domain concepts, and boundary meanings that constrain wire semantics.
- `backend-construction-engineer`: approved domain model/invariants and domain decisions (as constraints, not implementation instructions).
- `quality-engineering` / gate owners: traceable domain evidence only; no QG verdict.

## Must not do / does not own

- Requirement truth or baseline approval (owns requirements handoff consumption only).
- System architecture decomposition, ADRs, or QAS verdicts.
- Physical schema, indexes, storage technology, or migration execution.
- API wire contracts, transport/error-envelope details, or broker/runtime guarantees.
- Deployment topology, infrastructure, production execution, or security certification.
- Code implementation, test verdicts, or independent QG verdicts.

## Handoff rule

Every handoff names the receiving owner, artifact IDs/versions, source evidence, assumptions/open questions/conflicts, and acceptance conditions. If a request crosses an ownership boundary, preserve relevant context and create a Handoff; do not absorb the other owner's responsibility.
