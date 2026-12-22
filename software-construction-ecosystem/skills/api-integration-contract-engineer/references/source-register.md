# Source Register — API & Integration Contract Engineer

Accessed/reviewed: `2026-12-20`. Official sources are guidance/input references; their authority and applicability must be decided per project. Pin version-specific documentation to the deployed/target technology version rather than assuming `/current` matches it.

## SRC-API-001 — OpenAPI Specification v3.2.1

- URL: <https://spec.openapis.org/oas/v3.2.1.html>
- Purpose: OAS v3.2.1 is listed by the official version index and the specification records publication on 2026-09-10. Confirm the chosen validator, generator and gateway support before adopting this dialect.
- Status: `Registered`; confirm current revision and applicability before relying on version-sensitive behavior.
- Owner: skill maintainer / domain reviewer

## SRC-API-002 — OpenAPI Specification versions and schemas

- URL: <https://spec.openapis.org/oas/>
- Purpose: Official version index; notes schema validation does not necessarily catch every specification violation.
- Status: `Registered`; confirm current revision and applicability before relying on version-sensitive behavior.
- Owner: skill maintainer / domain reviewer

## SRC-API-003 — AsyncAPI Specification

- URL: <https://www.asyncapi.com/docs/reference/specification/v3.1.0>
- Purpose: AsyncAPI 3.1.0 was released 2026-01-31; use for message-driven API description when chosen tooling and protocol bindings support the version.
- Status: `Registered`; confirm current revision and applicability before relying on version-sensitive behavior.
- Owner: skill maintainer / domain reviewer

## SRC-API-004 — JSON Schema Specification

- URL: <https://json-schema.org/specification>
- Purpose: Official JSON Schema Draft 2020-12 specification; pin the exact dialect and validator implementation used by the project.
- Status: `Registered`; confirm current revision and applicability before relying on version-sensitive behavior.
- Owner: skill maintainer / domain reviewer

## SRC-API-005 — RFC 9457 — Problem Details for HTTP APIs

- URL: <https://www.rfc-editor.org/rfc/rfc9457.html>
- Purpose: IETF standard for machine-readable HTTP problem details; obsoletes RFC 7807.
- Status: `Registered`; confirm current revision and applicability before relying on version-sensitive behavior.
- Owner: skill maintainer / domain reviewer

## SRC-API-006 — RFC 9110 — HTTP Semantics

- URL: <https://www.rfc-editor.org/rfc/rfc9110.html>
- Purpose: HTTP methods, status semantics and representation semantics.
- Status: `Registered`; confirm current revision and applicability before relying on version-sensitive behavior.
- Owner: skill maintainer / domain reviewer

## SRC-API-007 — OWASP API Security Top 10 2023

- URL: <https://owasp.org/www-project-api-security/>
- Purpose: Security risk prompts for contract authors; not a substitute for Security Engineering or QG-6.
- Status: `Registered`; confirm current revision and applicability before relying on version-sensitive behavior.
- Owner: skill maintainer / domain reviewer
