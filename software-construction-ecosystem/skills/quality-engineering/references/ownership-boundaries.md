# Ownership and Boundaries — Quality Engineering

**Primary owner:** `software-construction.quality-engineering`  
**Primary Archetype:** `Construction / Implementation`  
**Secondary Archetype:** `Design / Specification (test strategy and test architecture only)`

## In-scope responsibilities

- Risk-based test strategy, levels, types, traceability and exit criteria
- Test architecture, harnesses, fixtures, factories and synthetic datasets
- Unit, component, integration, contract and E2E automation
- Flaky-test diagnosis, repeatability, coverage interpretation and reports
- CI test-stage scripts and integration with Platform Delivery

## Explicitly out of scope

- QG-3 verdicts, engineering audit findings or product certification
- Changing requirement meaning or acceptance semantics
- Implementing application features or integration adapters
- Owning deployment/IaC/promotion pipeline architecture
- Owning security policy or production incident command

## Boundary matrix

| Concern | Accountable owner | Contributing skill | Relationship | Handoff | Prohibited overlap |
| --- | --- | --- | --- | --- | --- |
| Test strategy/suites/fixtures | Quality Engineering | Backend/Frontend/Integration | Exclusive | Feature teams provide testability seams; QE owns shared test assets. | No feature implementation takeover. |
| Acceptance semantics | System Requirements | Quality Engineering | Shared Context | Translate approved criteria; return ambiguity. | No requirements rewrite. |
| Adapter-specific tests | System Integration | Quality Engineering | Primary + Contributing | Integration owns adapter checks; QE governs shared strategy. | Avoid duplicate harness. |
| CI delivery | Platform Delivery | Quality Engineering | Primary + Contributing | QE specifies test requirements; Platform owns pipeline. | No release pipeline ownership. |

## Audit independence

Provides strategy, suites and ValidationResults as evidence to QG-1/QG-2/QG-3/QG-6 as relevant. QG-3 independently owns engineering verdicts; QE must not grade its own output. The seven `software-levels` quality-gate skills retain exclusive ownership of their criteria, findings, scorecards and verdicts. **Do not issue a QG gate verdict.**
