# Project Type Profiles

> Profile library version: 1.0.0  
> Compatible skill version: functional-auditor 1.2.x

Project Type Profiles adapt the **evidence surfaces, review emphasis, scenario prompts, and scope boundaries** of
`functional-auditor` to the kind of software product being reviewed.

They do not create business requirements, prescribe domain policies, replace the core audit model, or certify technical
quality. The skill remains domain-neutral and technology-agnostic.

## Available profiles

| Profile | Suitable project shape | Main functional surfaces |
| --- | --- | --- |
| `frontend-client` | Web or desktop client application | User journeys, UI state, forms, navigation, client-side validation, API consumption |
| `backend-application` | Backend application, service, worker, or modular backend | API/application behavior, domain rules, authorization, data lifecycle, outcomes |
| `full-stack-application` | Product containing client and server surfaces | End-to-end journeys across UI, API, application/domain logic, persistence, and outputs |
| `api-integration-service` | API product, adapter, gateway, or system integration | Contracts, mapping, semantic compatibility, duplicate/replay, failure and reconciliation |
| `mobile-client` | Native or cross-platform mobile application | Mobile journeys, app lifecycle, permissions, offline/online behavior, deep links, notifications |
| `library-sdk` | Reusable package, library, framework, or SDK | Public API contracts, consumer-visible behavior, compatibility, errors, examples |
| `data-processing-pipeline` | ETL/ELT, batch, streaming, or data workflow | Ingestion, transformation, validation, lineage, replay, output and reconciliation |

Profiles are deliberately representative rather than exhaustive. A project may use a profile with adaptations, combine
component profiles, or use the core audit without a matching profile.

## How to select and use profiles

1. Read `PROFILE_MODEL.md` before selecting a profile.
2. Establish the agreed audit unit and scope from the user's request and project evidence.
3. Select one primary profile for a coherent product/audit unit. Add component profiles only where they describe
   distinct in-scope surfaces that the primary profile does not adequately cover.
4. Record the selection basis, confidence, profile version, included components, and exclusions.
5. Validate each suggested review dimension as `Applicable`, `Not Applicable`, `Not Assessed`, or `Blocked`. A profile
   suggestion is not proof that a function exists or is required.
6. Load only the selected profile files. If no profile fits, use the core skill and record `Custom / no matching
   profile`; do not force a poor fit.
7. Keep a domain extension separate and orthogonal. For example, a full-stack accounting product may use
   `full-stack-application` plus the financial-accounting domain extension.

## Common selection examples

| Project shape / audit scope | Suggested profile choice | Important boundary |
| --- | --- | --- |
| Standalone web UI consuming an external API | `frontend-client` | The external API is a dependency unless explicitly included in scope |
| Backend business service with APIs and workers | `backend-application` | Do not require a UI profile for a headless service |
| Connector whose main purpose is translating/synchronizing systems | `api-integration-service` | Assess contract semantics and reconciliation; do not presume exactly-once delivery |
| Product containing its own client, backend, and data store | `full-stack-application` | Use frontend/backend component lenses without duplicate capability counts |
| Mobile client using a remote backend | `mobile-client` | The remote backend is not automatically in scope |
| Reusable SDK and a separate web application in one monorepo | Separate `library-sdk` and `frontend-client` audit units | Assess their integration separately when in scope |
| Full-stack accounting product | `full-stack-application` + financial-accounting domain extension | Product shape and accounting policy prompts are independent |
| Microservice or modular monolith | Choose profile by functional product/component shape; record topology separately | Architecture style is not itself a Project Type Profile |

## Profile files

- `PROFILE_MODEL.md` — selection, composition, applicability, precedence, and governance rules.
- `TEMPLATE.md` — standard contract for authoring a new profile.
- `profiles/*.profile.md` — profile definitions.

## Important boundaries

- User-approved scope and project-specific requirements take precedence over profile defaults.
- Repository signals are clues, not proof. A framework or directory name alone does not establish the product type.
- Architecture/deployment topology (monolith, modular monolith, microservices, serverless, event-driven, monorepo) is
  recorded as a separate facet; it is not automatically a project type.
- A profile never changes evidence classes, capability statuses, verification gates, severity, confidence, or readiness
  rules.
- `Not Applicable` requires a defensible scope or product-design rationale. Missing evidence is `Not Assessed` or
  `Blocked`, not `Not Applicable`.
- Do not count the same capability twice when component profiles are composed.
