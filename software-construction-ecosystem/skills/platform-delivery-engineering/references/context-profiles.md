# Context Profile Registry — Platform Delivery Engineering

**Registry status:** Draft. All Profile compatibility evaluations are `NOT ASSESSED`. Profile identifiers are namespaced to this skill.

A Profile is a scoped configuration declaration, not evidence of capability. A technology Profile does not prove that the skill has been run successfully on that technology. The caller must provide project facts and resolve conflicting Profile dimensions before execution.

| Profile ID | Version | Dimension | Purpose | Compatibility | Incompatibility | Composition effect | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `software-construction.platform-delivery-engineering.product-workload-api-service` | 1.0.0 | product_workload | Service build and release pipelines | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.platform-delivery-engineering.product-workload-web-application` | 1.0.0 | product_workload | Frontend/static asset pipeline | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.platform-delivery-engineering.architecture-modular-monolith` | 1.0.0 | architecture | Single deployable build | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.platform-delivery-engineering.architecture-service-based` | 1.0.0 | architecture | Multiple independently versioned services | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.platform-delivery-engineering.technology-container-oci` | 1.0.0 | technology | OCI image workflows | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.platform-delivery-engineering.technology-kubernetes` | 1.0.0 | technology | Kubernetes deployment artifacts | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.platform-delivery-engineering.environment-ci-cd` | 1.0.0 | environment | Automated CI and delivery | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.platform-delivery-engineering.environment-staging` | 1.0.0 | environment | Staging dry-run and promotion | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.platform-delivery-engineering.environment-production-readonly` | 1.0.0 | environment | Read-only inspection; no deployment | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |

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

- **Declared scope:** CI/CD/IaC/release/rollback artifacts; production changes require explicit approval.
- Undeclared profiles/stacks are NOT ASSESSED.
