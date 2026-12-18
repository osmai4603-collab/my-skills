# Frontend Client Project Profile

> Profile ID: `frontend-client`  
> Profile version: 1.0.0  
> Status: Reviewed  
> Compatible skill version: functional-auditor 1.2.x  
> Profile category: Primary / Component

## 1. Purpose and intended project shape

For user-facing client applications such as web SPAs, server-rendered web frontends, desktop clients, and browser-based
portals. It focuses on user-visible functional behavior and the client application's interaction with APIs or local
services.

This profile does not presume a specific framework, UI design system, or business domain.

## 2. Applicability signals and cautions

Signals include navigable views/routes, user interaction handlers, forms, client state, view models, and client-side API
calls. A frontend directory or framework dependency alone is not sufficient; confirm the actual product boundary and
user-facing role.

## 3. Scope surfaces

| Surface | Candidate review focus |
| --- | --- |
| Navigation and routes | Entry points, guards, deep links, back/forward behavior, unknown routes |
| Forms and input | Required/conditional fields, validation feedback, draft preservation, duplicate submission |
| UI state | Loading, empty, success, error, stale, disabled, and retry states |
| User journeys | Discoverability, completion, cancellation, return paths, handoffs |
| Client-side rules | Presentation-level calculations and validation against authoritative requirements |
| API consumption | Request construction, response mapping, error handling, timeout and retry behavior |
| Session and permissions | Display behavior and graceful handling of denied/expired access; server enforcement must be separately verified |
| Outputs | Displayed totals/status/history, export/download initiation, user-visible notification |
| Accessibility/usability | Interaction paths and accessibility observations supported by actual tests/evidence |

## 4. Functional review dimensions

Review all applicable core dimensions and consider:

- Can users reach every in-scope action through supported routes and navigation?
- Do success, empty, loading, validation, permission-denied, and failure states lead to understandable outcomes?
- Are client-side validations consistent with sourced rules and backed by authoritative server-side enforcement where
  required?
- Are repeated clicks, refreshes, back navigation, stale data, and interrupted journeys handled coherently?
- Are unsaved changes, draft recovery, and cancellation behaviors defined and verified where required?
- Are API errors and business rejections distinguished and presented accurately?
- Do filters, sorting, pagination, search, and displayed values preserve the expected meaning?
- Do responsive or device-specific interaction modes alter functional behavior where applicable?

## 5. Typical evidence sources and claim boundaries

| Evidence source | May support | Cannot prove alone |
| --- | --- | --- |
| Product requirements, user stories, designs | Intended journey and acceptance behavior | Actual implementation or runtime behavior |
| UI source, routes, state management, validators | Implemented client logic and visible flows | Successful behavior in a running browser/device |
| Component/unit tests | Tested component or state behavior | End-to-end user journey or backend authorization |
| Browser/device E2E results | Executed user journeys in the tested environment | Untested roles, devices, browsers, or backend conditions |
| API mocks/fixtures | Client behavior against fixture contracts | Real API compatibility or server correctness |
| Network traces and API contract tests | Actual client/server interaction for observed cases | All integration cases or data persistence unless verified |
| Accessibility test results | Tested accessibility criteria and environment | Formal conformance beyond the tested standard/scope |

## 6. Scenario prompts

Consider, when required: first visit, authenticated and unauthenticated entry, deep link, form invalid/valid submission,
server validation rejection, loading/empty/error states, timeout, retry, duplicate submission, stale session, access
denied, refresh during workflow, browser navigation, offline transition, and output/download failure.

Do not treat the list as mandatory features. Confirm applicability and expected behavior from project sources.

## 7. Integration and external dependencies

Identify each API or client-side integration, the source of truth for business rules, request/response mapping,
authentication/session behavior, error semantics, idempotency expectations, and user feedback. Do not claim server
authorization, transactional persistence, or backend business correctness from frontend evidence alone.

## 8. Profile limitations and non-goals

This profile does not certify backend logic, database integrity, security, performance, deployment, or formal
accessibility conformance. It may identify symptoms or integration risks and refer deeper verification to the
appropriate audit.

## 9. Report additions

Include a client journey/state coverage table and a list of API dependencies whose server-side behavior was outside the
inspected scope.

## 10. QA coverage

`QA-11`, `QA-14`, `QA-17`.

## 11. Change history

| Version | Date | Change | Reviewer |
| --- | --- | --- | --- |
| 1.0.0 | 2026-12-18 | Initial reviewed profile | functional-auditor maintainers |
