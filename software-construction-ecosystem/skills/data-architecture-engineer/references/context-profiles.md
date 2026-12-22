# Context & Environment Profiles — data-architecture-engineer

**Owner:** `software-construction.data-architecture-engineer`  
**Status:** `Draft — Not Approved`  
**Profile definitions:** version `1.0.0` each; validation `NOT ASSESSED`.

Profiles represent independent dimensions and may be composed only through an explicit Profile Resolution. The definitions below are draft constraints, not evidence of operational support.

| Profile ID | Version | Dimension | Owner | Compatibility | Incompatibility | Composition effect | Status / validation |
|---|---|---|---|---|---|---|---|
| `software-construction.architecture-relational-database` | `1.0.0` | `architecture` | `software-construction.data-architecture-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Relational database data model and relational integrity design. |
| `software-construction.technology-postgresql` | `1.0.0` | `technology` | `software-construction.data-architecture-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — PostgreSQL-specific physical design; discover the target major version. |
| `software-construction.product-workload-transactional-oltp` | `1.0.0` | `product_workload` | `software-construction.data-architecture-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Transactional workload with concurrent writes and consistency constraints. |
| `software-construction.product-workload-analytics-olap` | `1.0.0` | `product_workload` | `software-construction.data-architecture-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Analytical workload with aggregations and read-heavy access patterns. |
| `software-construction.assurance-regulated-or-sensitive` | `1.0.0` | `assurance_regulation` | `software-construction.data-architecture-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — Sensitive or regulated data handling constraints. |
| `software-construction.scale-high-volume` | `1.0.0` | `scale_constraints` | `software-construction.data-architecture-engineer` | Not established; resolve explicitly | Not established; detect and report conflicts | Adds or restricts the described context; no unlisted override | Draft / Not Assessed — High-volume scale assumptions requiring measured workload evidence. |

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

- **Declared data stores:** relational / PostgreSQL profiles only (as declared). NoSQL/NewSQL/graph/time-series = NOT ASSESSED until profiled and evaluated.
- Production migration execution requires explicit approval; design-only by default.
