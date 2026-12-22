# Context Profiles — solution-architecture-engineer

All profiles are `draft` / `NOT ASSESSED`. Resolution must be recorded in `ProfileResolutionRecord`.

| Profile ID | Version | Dimension | Intended use | Key constraints | Incompatible with | Status |
|---|---:|---|---|---|---|---|
| `software-construction.solution-architecture.profile.greenfield-web` | 0.1.1 | product-workload+lifecycle | New web product | prefer simplest viable architecture; explicit NFRs | brownfield-modernization | draft/NOT ASSESSED |
| `software-construction.solution-architecture.profile.brownfield-modernization` | 0.1.0 | lifecycle | Existing system evolution | require baseline evidence, compatibility, migration/rollback | greenfield-only assumptions | draft/NOT ASSESSED |
| `software-construction.solution-architecture.profile.modular-monolith` | 0.1.0 | architecture-style | Single deployable modular system | enforce module boundaries; avoid distributed complexity by default | uncontrolled distributed txns | draft/NOT ASSESSED |
| `software-construction.solution-architecture.profile.service-based` | 0.1.0 | architecture-style | Independently deployable services | define service ownership/contracts/ops readiness | no-ops/no-observability context | draft/NOT ASSESSED |
| `software-construction.solution-architecture.profile.event-driven` | 0.1.0 | architecture-style | Async/event integration | define delivery semantics/idempotency/ordering/ DLQ as constraints | strict synchronous-only assumption | draft/NOT ASSESSED |
| `software-construction.solution-architecture.profile.regulated` | 0.1.0 | assurance-regulation | Regulated domain | enforce auditability, data residency/privacy constraints, ADR evidence | weakening controls | draft/NOT ASSESSED |
| `software-construction.solution-architecture.profile.high-availability` | 0.1.0 | scale-constraint | HA/scale-sensitive systems | require QAS for availability/latency/capacity; failure modes | unspecified SLO/SLI for critical paths | draft/NOT ASSESSED |

## Composition rules

- Compose by distinct dimensions only; record rationale.
- More restrictive rule wins (security/regulatory > contractual > NFR > preference).
- Unknown/incompatible => `Profile Conflict` and stop affected decision.
- Lifecycle is recorded separately (`greenfield|brownfield_evolution|targeted_change`).
