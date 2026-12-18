# Full-Stack Application Project Profile

> Profile ID: `full-stack-application`  
> Profile version: 1.0.0  
> Status: Reviewed  
> Compatible skill version: functional-auditor 1.2.x  
> Profile category: Primary / Composite

## 1. Purpose and intended project shape

For a product whose in-scope behavior spans one or more user-facing clients (web, desktop, or mobile) and a server-side
application/API, typically with persistence or external dependencies. This is a composite profile for end-to-end
functional outcomes.

## 2. Applicability signals and cautions

Confirm that client and server components belong to the same agreed product/audit unit and that their interaction is in
scope. A frontend that merely calls an external vendor API is not automatically a full-stack product. A monorepo may
contain multiple independent audit units rather than one full-stack system.

## 3. Scope surfaces

| Surface | Candidate review focus |
| --- | --- |
| User journeys | End-to-end completion, alternate paths, feedback, and recovery |
| Client behavior | Routes, forms, UI states, validation, session, and API consumption |
| API/application behavior | Contracts, orchestration, authorization, errors, and outcomes |
| Domain behavior | Rules, invariants, lifecycle, and calculations from authoritative sources |
| Persistence effects | Whether expected business changes are visible and consistent where evidence permits |
| Cross-layer consistency | Client/API validation, status meanings, identifiers, error semantics, and displayed values |
| Integrations | Downstream effects, asynchronous completion, reconciliation, and failure handling |

## 4. Functional review dimensions

Build one end-to-end trace for each material capability: actor action → client state/request → API contract →
application/domain behavior → persisted or emitted result → user-visible outcome. Record evidence at each boundary and
clearly identify missing layers.

Use `frontend-client` or `mobile-client` for the in-scope client surfaces, and `backend-application` for the server
surface, only where those component lenses add distinct coverage. Keep one capability inventory and one finding per
underlying defect; link component-level observations instead of duplicating scores or counts.

Review partial failures between layers, including client timeout after server success, repeated submission, asynchronous
processing, stale client state, and mismatched status/error mapping when those scenarios are relevant and sourced.

## 5. Typical evidence sources and claim boundaries

Use evidence from both client and server: requirements, UI source and tests, API contracts, handler/application/domain
code, database schema, integration tests, runtime traces, and acceptance evidence. A unit test in one layer cannot prove
an end-to-end outcome. A mocked API does not prove actual client/server compatibility. A successful UI display does not
prove durable persistence unless persistence is independently evidenced.

## 6. Scenario prompts

Consider, when applicable: successful user journey; client validation versus server validation; permission denial at
server boundary; lost response after server commit; repeated submission; stale state; asynchronous pending/completion;
downstream rejection; cancellation/correction; browser/app refresh; and reconciliation between stored and displayed
status.

## 7. Integration and external dependencies

Map internal client/server boundaries and external systems. Identify which component owns each business decision and
record contract and state mappings. Verify consistency without assuming every component is in scope.

## 8. Profile limitations and non-goals

This profile does not replace separate architecture, security, database, performance, accessibility, deployment, or
production-readiness reviews. It does not imply that every layer is accessible in the audit environment.

## 9. Report additions

Provide an end-to-end boundary trace table and a component coverage matrix. Clearly list uninspected layers and their
impact. Avoid double-counting capabilities, findings, or scores when component lenses are used.

## 10. QA coverage

`QA-13`, `QA-15`, `QA-16`.

## 11. Change history

| Version | Date | Change | Reviewer |
| --- | --- | --- | --- |
| 1.0.0 | 2026-12-18 | Initial reviewed profile | functional-auditor maintainers |
