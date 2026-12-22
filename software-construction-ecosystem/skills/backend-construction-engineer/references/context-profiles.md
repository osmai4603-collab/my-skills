# Context & Environment Profiles — backend-construction-engineer

**Owner:** `software-construction.backend-construction-engineer`  
**Status:** `Draft — Not Approved`  
**Profile definitions:** version `1.0.0` each; validation `NOT ASSESSED`.

Profiles represent independent dimensions and may be composed only through an explicit Profile Resolution. The definitions below are draft constraints, not evidence of operational support.

| Profile ID | Version | Dimension | Owner | Compatibility | Incompatibility | Composition effect | Status / validation |
|---|---|---|---|---|---|---|---|
| `software-construction.product-workload-api-service` | `1.0.0` | `product_workload` | `software-construction.backend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Backend API service workload. |
| `software-construction.technology-go-backend` | `1.0.0` | `technology` | `software-construction.backend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Go backend implementation; discover go.mod/toolchain and current repo conventions. |
| `software-construction.architecture-modular-monolith` | `1.0.0` | `architecture` | `software-construction.backend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Preserve module ownership and dependency direction. |
| `software-construction.architecture-service-based` | `1.0.0` | `architecture` | `software-construction.backend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Implement only already-approved service boundaries. |
| `software-construction.environment-local-dev` | `1.0.0` | `environment` | `software-construction.backend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Scoped local code changes and tests. |
| `software-construction.environment-ci` | `1.0.0` | `environment` | `software-construction.backend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Inspect CI outcomes without mutating protected CI secrets. |
| `software-construction.environment-production-readonly` | `1.0.0` | `environment` | `software-construction.backend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Production inspection only; no writes or deployment. |
| `software-construction.assurance-sensitive-data` | `1.0.0` | `assurance_regulation` | `software-construction.backend-construction-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Minimize and redact sensitive data. |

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

- **Language/runtime (declared):** Go (primary). Other runtimes (Node/Python/Java/etc.) = NOT ASSESSED / unsupported until evaluated.
- **Architecture:** modular monolith / service-based (as declared profiles only).
- **DB interaction:** via approved contracts/migrations owned by Data Architecture; no direct prod mutation.
- Any undeclared stack => `profile-not-determined` / NOT SUPPORTED.
