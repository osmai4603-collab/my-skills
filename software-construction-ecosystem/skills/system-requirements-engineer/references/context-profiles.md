# Context & Environment Profiles — System Requirements Engineer

**Owner:** `software-construction.system-requirements-engineer`  
**Registry version:** `1.0.0` · **Status:** `Draft — Not Approved`  
**Validation:** `NOT ASSESSED` for every Profile

Profiles are candidate context definitions. They do not establish operational support until tested. Machine-readable definitions under `profiles/` use `ContextProfile@1.0.0`.

| Profile ID | Version | Dimension | Compatibility | Incompatibility | Composition effect | Status / validation |
|---|---:|---|---|---|---|---|
| `software-construction.web-application-requirements` | 1.0.0 | `product_workload` | Not established; resolve explicitly | Not established; detect conflicts | Adds browser, identity, session, accessibility, privacy, resilience and client/server boundary discovery prompts where relevant | Draft / NOT ASSESSED |
| `software-construction.api-service-requirements` | 1.0.0 | `product_workload` | Not established; resolve explicitly | Not established; detect conflicts | Adds API consumers, contract/versioning, rate, latency, error, idempotency, authentication and compatibility concerns | Draft / NOT ASSESSED |
| `software-construction.mobile-application-requirements` | 1.0.0 | `product_workload` | Not established; resolve explicitly | Not established; detect conflicts | Adds device, OS, network, offline, permissions, accessibility, lifecycle and distribution constraints | Draft / NOT ASSESSED |
| `software-construction.enterprise-information-system-requirements` | 1.0.0 | `product_workload` | Not established; resolve explicitly | Not established; detect conflicts | Adds roles, workflows, segregation of duties, master data, audit, integration and configuration scope | Draft / NOT ASSESSED |
| `software-construction.data-platform-requirements` | 1.0.0 | `product_workload` | Not established; resolve explicitly | Not established; detect conflicts | Adds data lineage, ingestion, quality, timeliness, retention, access, volume and recovery concerns | Draft / NOT ASSESSED |
| `software-construction.privacy-sensitive-requirements` | 1.0.0 | `assurance_regulation` | Not established; may compose only after jurisdiction/policy review | Potential conflict when applicable obligations differ | Strengthens data minimization, purpose, consent/authority, retention, access, deletion, audit and privacy impact discovery | Draft / NOT ASSESSED |
| `software-construction.regulated-domain-requirements` | 1.0.0 | `assurance_regulation` | Not established; resolve per jurisdiction and domain | Do not compose conflicting authority interpretations | Adds obligation register, applicability owner, evidence, validation and approval questions; never declares compliance | Draft / NOT ASSESSED |
| `software-construction.high-scale-requirements` | 1.0.0 | `scale_constraints` | Not established; requires workload evidence | Not established; detect conflicts with availability/cost constraints | Adds workload model, peak/average, growth, concurrency, latency distribution, capacity and recovery targets | Draft / NOT ASSESSED |

## Profile resolution rules

1. Select only Profiles relevant to the system and task. Record ID, version, dimension and selection source (`user`, `inferred`, `policy`).
2. `inferred` selection must have an evidence basis; ask when ambiguity changes applicable obligations or quality targets.
3. Do not assume compatibility because Profiles use different dimensions. Compatibility is unestablished until tested.
4. Intersect constraints; apply the more restrictive mandatory constraint unless an authorized higher-level policy explicitly governs.
5. A `replace` composition effect is forbidden without exact target rule IDs and authority reference.
6. No Profile may weaken legal, security, privacy, contractual or policy requirements.
7. An unresolved material conflict produces `Profile Conflict`; block affected decisions and record `ProfileResolutionRecord`.
8. Lifecycle mode (`greenfield`, `brownfield_evolution`, `targeted_change`) is recorded separately and is not itself a Profile.
9. Technology Profiles are optional and should be selected only when technology constraints affect requirements; the skill remains technology-neutral by default.

## Validation status

All Profiles are candidate definitions. Do not report them as supported, approved or verified until compatible, incompatible, boundary and negative composition scenarios have been executed and independently reviewed.
