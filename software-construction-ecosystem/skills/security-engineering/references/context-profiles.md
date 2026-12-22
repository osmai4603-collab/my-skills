# Context Profile Registry — Security Engineering

**Registry status:** Draft. All Profile compatibility evaluations are `NOT ASSESSED`. Profile identifiers are namespaced to this skill.

A Profile is a scoped configuration declaration, not evidence of capability. A technology Profile does not prove that the skill has been run successfully on that technology. The caller must provide project facts and resolve conflicting Profile dimensions before execution.

| Profile ID | Version | Dimension | Purpose | Compatibility | Incompatibility | Composition effect | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `software-construction.security-engineering.product-workload-public-api` | 1.0.0 | product_workload | Internet-facing API boundary | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.security-engineering.product-workload-web-application` | 1.0.0 | product_workload | Browser/session trust model | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.security-engineering.architecture-service-based` | 1.0.0 | architecture | Service identity and east-west trust | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.security-engineering.architecture-event-driven` | 1.0.0 | architecture | Broker and message trust boundaries | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.security-engineering.assurance-sensitive-data` | 1.0.0 | assurance_regulation | Confidentiality and retention controls | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.security-engineering.assurance-regulated-system` | 1.0.0 | assurance_regulation | Supplied regulatory control mapping | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.security-engineering.environment-production-readonly` | 1.0.0 | environment | Read-only production evidence inspection | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.security-engineering.environment-isolated-security-test` | 1.0.0 | environment | Isolated permitted security validation | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |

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

- **Declared scope:** threat modeling/control specs/security verification artifacts; no QG-6 independent verdict ownership.
- Undeclared profiles/stacks are NOT ASSESSED.
