# Context & Environment Profiles — api-integration-contract-engineer

**Owner:** `software-construction.api-integration-contract-engineer`  
**Status:** `Draft — Not Approved`  
**Profile definitions:** version `1.0.0` each; validation `NOT ASSESSED`.

Profiles represent independent dimensions and may be composed only through an explicit Profile Resolution. The definitions below are draft constraints, not evidence of operational support.

| Profile ID | Version | Dimension | Owner | Compatibility | Incompatibility | Composition effect | Status / validation |
|---|---|---|---|---|---|---|---|
| `software-construction.architecture-http-rest` | `1.0.0` | `architecture` | `software-construction.api-integration-contract-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Synchronous HTTP REST interface design. |
| `software-construction.architecture-async-messaging` | `1.0.0` | `architecture` | `software-construction.api-integration-contract-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Asynchronous message/event contract design. |
| `software-construction.architecture-webhook` | `1.0.0` | `architecture` | `software-construction.api-integration-contract-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Webhook producer/consumer contract design. |
| `software-construction.technology-openapi-3-1` | `1.0.0` | `technology` | `software-construction.api-integration-contract-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — OpenAPI 3.1.x (canonical ID aligned to 3.1 line; tool/version pin required per project). |
| `software-construction.technology-asyncapi-3-1` | `1.0.0` | `technology` | `software-construction.api-integration-contract-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — AsyncAPI 3.1.0; verify validator/generator support. |
| `software-construction.assurance-public-partner-api` | `1.0.0` | `assurance_regulation` | `software-construction.api-integration-contract-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Public/partner API compatibility and lifecycle controls. |
| `software-construction.product-workload-internal-service` | `1.0.0` | `product_workload` | `software-construction.api-integration-contract-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Internal service contracts; internal does not imply trusted or unauthenticated. |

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

## Version note (P1-03)

- Canonical profile ID uses `openapi-3-1` to match the OpenAPI 3.1 line. Any prior draft text mentioning `3.2` was a typo/inconsistency (INT-09) and is superseded by this row. Tooling MUST be pinned to the exact supported minor/patch version in the engagement record.
