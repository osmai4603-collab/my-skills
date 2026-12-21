# Ownership and Boundaries — Observability & Operations Engineering

**Primary owner:** `software-construction.observability-operations-engineering`  
**Primary Archetype:** `Construction / Implementation`  
**Secondary Archetype:** `Design / Specification (SLI/SLO, telemetry and operational design)`

## In-scope responsibilities

- Telemetry conventions, instrumentation and context propagation
- Structured logs, metrics, traces and correlation identifiers
- SLI/SLO specifications and service health indicators
- Dashboards, alert rules, routing metadata and runbooks
- Diagnostics, incident-readiness, recovery and operational validation assets
- Health/readiness semantics, dependency and capacity indicators

## Explicitly out of scope

- Independent QG-5 verdict or production-readiness certification
- Owning product feature behavior or deployment pipelines
- Production on-call/incident-command authority unless separately appointed
- Capturing secrets or unnecessary customer/personal data in telemetry
- Changing service SLO commitments without service/business owner approval

## Boundary matrix

| Concern | Accountable owner | Contributing skill | Relationship | Handoff | Prohibited overlap |
| --- | --- | --- | --- | --- | --- |
| Telemetry and observability standards | Observability & Operations | Backend/Frontend/Integration | Primary + Contributing | Feature owners add business instrumentation using approved conventions. | No feature code ownership. |
| Build/deploy metadata | Platform Delivery | Observability & Operations | Shared Context | Platform emits release events; Observability consumes them. | No release pipeline ownership. |
| Live operations/incident command | Authorized Operations Owner | Observability & Operations | Referral | Skill provides runbooks/diagnostic assets. | No production authority by default. |
| Operational verdict | QG-5 | Observability & Operations | Referral | Provide evidence. | No QG-5 verdict. |

## Audit independence

QG-5 owns operational readiness verdicts. Observability & Operations produces telemetry, SLI/SLO, alerts, runbooks and recovery evidence; it does not certify production readiness. No QG verdict. The seven `software-levels` quality-gate skills retain exclusive ownership of their criteria, findings, scorecards and verdicts. **Do not issue a QG gate verdict.**
