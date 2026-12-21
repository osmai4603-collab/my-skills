# Ownership and Boundaries — System Integration Engineer

**Primary owner:** `software-construction.system-integration-engineer`  
**Primary Archetype:** `Construction / Implementation`  
**Secondary Archetype:** `None`

## In-scope responsibilities

- Cross-system adapters, anti-corruption layers and protocol bridges
- Service/module integration and event/message producers and consumers
- External connectors and partner integration workflows
- Cross-boundary orchestration within approved architecture
- Integration-specific contract, smoke and E2E wiring tests
- Idempotency, retry, timeout, ordering, backpressure and failure handling

## Explicitly out of scope

- Changing domain semantics, system boundaries or integration topology without approval
- Redefining API, event or data contracts
- Reimplementing internal Backend/Frontend features
- Owning shared test strategy/test harness architecture; Quality Engineering owns those
- Owning CI/CD release pipelines or production operations

## Boundary matrix

| Concern | Accountable owner | Contributing skill | Relationship | Handoff | Prohibited overlap |
| --- | --- | --- | --- | --- | --- |
| Adapters and cross-system flows | System Integration | Backend/Frontend | Primary + Contributing | Feature teams provide ports; Integration connects them. | No internal feature rewrite. |
| API/event semantics | API Contract | System Integration | Shared Context | Implement versioned contract; raise change request. | No unilateral contract changes. |
| Data meaning/mapping | Data Architecture | System Integration | Shared Context | Data owner supplies mapping definitions. | No guessed field meaning. |
| Test strategy | Quality Engineering | System Integration | Primary + Contributing | Integration owns its adapter checks; QE owns shared suite architecture. | Avoid duplicate test platform. |

## Audit independence

Provides adapters and integration scenario evidence for QG-2/QG-3/QG-5/QG-6; those gates retain all independent verdicts. No QG verdict. The seven `software-levels` quality-gate skills retain exclusive ownership of their criteria, findings, scorecards and verdicts. **Do not issue a QG gate verdict.**
