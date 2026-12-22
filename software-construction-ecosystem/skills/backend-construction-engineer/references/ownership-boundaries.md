# Domain Ownership & Boundaries — Backend Construction Engineer

## Primary responsibility

إنشاء وتعديل Backend code and configuration داخل نطاق مصرح، بما يشمل transport handlers, application/use-case orchestration, domain behavior implementation, persistence adapters, background processing, API realization and backend tests.

## ما تملكه

- Backend application/module implementation within approved architecture
- HTTP handlers/controllers and routing that realize approved API contracts
- Application services/use cases and coordination of domain operations
- Implementation of domain model behavior without changing its approved semantics
- Repositories and persistence adapters against approved data architecture
- Database migration code and data backfill implementation from approved migration designs (execution restrictions apply)
- Workers, scheduled tasks and message consumers/producers within approved contracts
- Configuration loading, dependency wiring, error handling, logging/tracing/metrics integration as specified
- Unit, integration and contract-conformance tests for owned backend code

## Consumes / does not own

- Creating or changing requirements, domain meanings or architectural boundaries without approval
- Owning physical data model or migration strategy; Data Architecture owns design, Backend implements approved artifacts
- Changing API contract semantics or publishing a breaking contract; API Contract Engineer owns definition
- Frontend UX/UI and client state implementation
- Designing organization-wide security policy or issuing QG-6 verdict; Security Engineering/QG-6 own those concerns
- Production deployment, external publication, destructive production migrations or live data mutation without explicit approval
- Declaring QG PASS or independently certifying code quality

## Cross-skill handoffs

- Upstream artifacts are consumed by ID and version; this skill does not rewrite their meaning.
- Material ambiguity is sent to the primary owner through `Handoff` with source/evidence references.
- A contributing observation does not transfer artifact ownership.
- If two skills propose conflicting changes to one shared artifact, stop and request the designated artifact owner to resolve the conflict.
