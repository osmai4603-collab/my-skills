# Context Profile Registry — UX/UI Design Engineer

**Registry status:** Draft. All Profile compatibility evaluations are `NOT ASSESSED`. Profile identifiers are namespaced to this skill.

A Profile is a scoped configuration declaration, not evidence of capability. A technology Profile does not prove that the skill has been run successfully on that technology. The caller must provide project facts and resolve conflicting Profile dimensions before execution.

| Profile ID | Version | Dimension | Purpose | Compatibility | Incompatibility | Composition effect | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `software-construction.ux-ui-design-engineer.product-workload-web-application` | 1.0.0 | product_workload | Responsive browser experiences | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.ux-ui-design-engineer.product-workload-mobile-application` | 1.0.0 | product_workload | Mobile-first and touch interactions | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.ux-ui-design-engineer.product-workload-erp` | 1.0.0 | product_workload | Dense enterprise workflows and role-driven screens | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.ux-ui-design-engineer.technology-react-typescript` | 1.0.0 | technology | React handoff conventions only | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.ux-ui-design-engineer.technology-flutter-dart` | 1.0.0 | technology | Flutter handoff conventions only | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.ux-ui-design-engineer.assurance-accessibility-wcag22` | 1.0.0 | assurance_regulation | Explicit WCAG 2.2 design criteria | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |
| `software-construction.ux-ui-design-engineer.environment-rtl-localized` | 1.0.0 | environment | RTL/LTR and locale-specific behavior | Compatible when project context confirms need and dependencies | Conflicts require explicit resolution; no implicit override | `merge` only when non-conflicting; otherwise `requires_review` | Draft; operational compatibility `NOT ASSESSED` |

## Profile Conflict resolution

A conflict is any incompatible value, authority, source version or constraint across active Profiles. Never resolve a material conflict by silent precedence or assumption. Mark the affected output blocked pending an authorized decision.

## Resolution rules

1. Capture Product/Workload, Technology, Architecture, Environment, Assurance/Regulation and Scale/Constraint dimensions separately where applicable.
2. Record source, owner, version, selected values, assumptions and unresolved constraints in `ProfileResolutionRecord`.
3. Do not infer a Profile from repository file names alone where the consequence is material.
4. Conflicting requirements are `requires_review`; the skill must stop the affected work until the authorized owner resolves them.
5. `replace`/override composition requires explicit authority, target Profile and documented rationale; no silent precedence.
6. Mark unsupported or untested combinations `NOT ASSESSED`, not supported.

## Declared support matrix (P1-03)

- **Declared scope:** UX/UI design specifications, flows, IA, interaction states, design tokens/handoff artifacts.
- Not a frontend implementation skill; no production code ownership.
- Accessibility is "design-targeted" only (NOT ASSESSED as certification/compliance).
