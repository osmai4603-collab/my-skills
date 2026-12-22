# Context Profile Registry — Quality Engineering

**Registry status:** Draft. All Profile compatibility evaluations are `NOT ASSESSED`. Profile identifiers are namespaced to this skill.

A Profile is a scoped configuration declaration, not evidence of capability. A technology Profile does not prove that the skill has been run successfully on that technology. The caller must provide project facts and resolve conflicting Profile dimensions before execution.

| Profile ID | Version | Dimension | Purpose | Compatibility | Incompatibility | Composition effect | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `software-construction.quality-engineering.product-workload-api-service` | 1.0.0 | product_workload | API/provider-consumer testing | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.quality-engineering.product-workload-web-application` | 1.0.0 | product_workload | Browser and service tests | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.quality-engineering.product-workload-mobile-application` | 1.0.0 | product_workload | Mobile/device tests | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.quality-engineering.architecture-modular-monolith` | 1.0.0 | architecture | Module/component tests | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.quality-engineering.architecture-event-driven` | 1.0.0 | architecture | Replay/ordering/eventual consistency tests | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.quality-engineering.technology-go-test` | 1.0.0 | technology | Go test tooling after version discovery | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.quality-engineering.technology-playwright` | 1.0.0 | technology | Browser automation subject to compatibility | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.quality-engineering.environment-ci` | 1.0.0 | environment | Repeatable CI test jobs | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.quality-engineering.assurance-regulated-validation` | 1.0.0 | assurance_regulation | Evidence traceability/retention | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |

## Profile Conflict resolution

A conflict is any incompatible value, authority, source version or constraint across active Profiles. Never resolve a material conflict by silent precedence or assumption. Mark the affected output blocked pending an authorized decision.

## Resolution rules

1. Capture Product/Workload, Technology, Architecture, Environment, Assurance/Regulation and Scale/Constraint dimensions separately where applicable.
2. Record source, owner, version, selected values, assumptions and unresolved constraints in `ProfileResolutionRecord`.
3. Do not infer a Profile from repository file names alone where the consequence is material.
4. Conflicting requirements are `requires_review`; the skill must stop the affected work until the authorized owner resolves them.
5. `replace`/override composition requires explicit authority, target Profile and documented rationale; no silent precedence.
6. Mark unsupported or untested combinations `NOT ASSESSED`, not supported.

## Declared support matrix (P1-04)

- **Declared scope:** test strategy/plans/automation assets; no independent QG verdict ownership.
- Undeclared profiles/stacks are NOT ASSESSED.
