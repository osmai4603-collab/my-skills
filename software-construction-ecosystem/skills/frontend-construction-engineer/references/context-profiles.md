# Context & Environment Profiles — frontend-construction-engineer

**Owner:** `software-construction.frontend-construction-engineer`  
**Status:** `Draft — Not Approved`  
**Profile definitions:** version `1.0.0` each; validation `NOT ASSESSED`.

Profiles represent independent dimensions and may be composed only through an explicit Profile Resolution. The definitions below are draft constraints, not evidence of operational support.

| Profile ID | Version | Dimension | Owner | Compatibility | Incompatibility | Composition effect | Status / validation |
|---|---|---|---|---|---|---|---|
| `software-construction.technology-flutter-dart` | `1.0.0` | `technology` | `software-construction.frontend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Flutter/Dart application UI; discover SDK and existing architecture/state/routing conventions. |
| `software-construction.technology-react-typescript` | `1.0.0` | `technology` | `software-construction.frontend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — React/TypeScript web UI; discover installed versions and existing toolchain. |
| `software-construction.product-workload-web-application` | `1.0.0` | `product_workload` | `software-construction.frontend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Browser-based UI with keyboard, viewport, URL and responsive behavior. |
| `software-construction.product-workload-mobile-application` | `1.0.0` | `product_workload` | `software-construction.frontend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Touch-oriented cross-platform/mobile UI and lifecycle behavior. |
| `software-construction.product-workload-dashboard-admin` | `1.0.0` | `product_workload` | `software-construction.frontend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Data-dense administrative UI with filtering, pagination and access-aware affordances. |
| `software-construction.environment-local-dev` | `1.0.0` | `environment` | `software-construction.frontend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Scoped local source changes and tests. |
| `software-construction.environment-production-readonly` | `1.0.0` | `environment` | `software-construction.frontend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Production inspection only; no publish/deployment. |
| `software-construction.assurance-accessibility-targeted` | `1.0.0` | `assurance_regulation` | `software-construction.frontend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Apply a declared accessibility target and relevant platform guidance. |
| `software-construction.assurance-privacy-sensitive` | `1.0.0` | `assurance_regulation` | `software-construction.frontend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Minimize client-side storage and telemetry of sensitive data. |

## Composition rules

1. Select profiles by dimension; record profile ID, version and selection source (user, inferred or policy).
2. Do not assume two profiles are compatible merely because they occupy different dimensions.
3. `compatible_with` and `incompatible_with` are intentionally not asserted until scenario evaluation establishes them.
4. Effects may add, strengthen or restrict constraints. A `replace` effect must identify exact target rule IDs and a valid authority reference.
5. Intersect allowed scopes where multiple constraints apply; the more restrictive permission governs unless a higher authorized policy explicitly says otherwise.
6. Same-level unresolved conflicts result in `Profile Conflict`; stop the affected work rather than guess.
7. No Profile may weaken a mandatory legal, regulatory, security or contractual requirement.
8. Record the final `ProfileResolutionRecord` and the impact of unresolved or not-applicable rules.

## Validation status

All Profiles are draft definitions. Do not report any as operationally supported until the skill evaluation plan has executed compatible, incompatible and edge-case compositions with evidence.

## Declared support matrix (P1-03)

- **Declared stacks:** React/TypeScript (web) and Flutter/Dart (mobile/cross-platform) only when matching profile selected.
- Other frontend stacks/frameworks = NOT ASSESSED / unsupported until evaluated.
- Accessibility/privacy profiles constrain behavior but do not imply certification.
