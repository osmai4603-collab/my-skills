# Domain Ownership & Boundaries — API & Integration Contract Engineer

## Primary responsibility

امتلاك تعريف wire-level contract للواجهات المتزامنة وغير المتزامنة: العمليات والرسائل والمخططات والأخطاء والأمن المعلن والإصدار والتوافق وأمثلة التبادل، وتسليمها كعقود ذات إصدارات قابلة للتحقق.

## ما تملكه

- HTTP REST API contract design and OpenAPI documents
- Async messaging, event and webhook contracts using AsyncAPI or agreed format
- Request/response/message schemas and validation semantics
- Resource naming, operation semantics, status codes, pagination, filtering, sorting and concurrency preconditions
- Consistent machine-readable error contracts, including RFC 9457 where applicable
- API authentication/authorization scheme declaration as a contract, consuming security decisions
- Idempotency, retry expectations, timeout, rate/size limits and event delivery semantics as explicit contract behavior
- Versioning, compatibility, deprecation and consumer impact policies
- Contract examples, test vectors, compatibility and contract-test specifications

## Consumes / does not own

- Implementing handlers, controllers, application services, repositories or frontend API clients
- Defining business meaning or rules outside approved domain requirements/model
- Choosing global system architecture or database schema
- Designing identity provider, authorization policy or threat model; Security Engineering owns those designs
- Deploying gateway, publishing API externally or changing a live API without authorization
- Claiming implementation conformance solely because the OpenAPI document validates

## Cross-skill handoffs

- Upstream artifacts are consumed by ID and version; this skill does not rewrite their meaning.
- Material ambiguity is sent to the primary owner through `Handoff` with source/evidence references.
- A contributing observation does not transfer artifact ownership.
- If two skills propose conflicting changes to one shared artifact, stop and request the designated artifact owner to resolve the conflict.
