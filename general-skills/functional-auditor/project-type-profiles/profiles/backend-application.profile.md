# Backend Application Project Profile

> Profile ID: `backend-application`  
> Profile version: 1.0.0  
> Status: Reviewed  
> Compatible skill version: functional-auditor 1.2.x  
> Profile category: Primary / Component

## 1. Purpose and intended project shape

For server-side applications, business services, backend modules, workers, and application services that expose or execute functional capabilities. Can be used with monoliths, modular monoliths, microservices, and serverless implementations; record topology separately.

## 2. Applicability signals and cautions

Signals include API handlers, application/use-case services, domain logic, background workers, persistence adapters, and server-side authorization. A repository containing server tooling or build scripts alone is not necessarily a backend product.

## 3. Scope surfaces

| Surface | Candidate review focus |
| --- | --- |
| Entry points and contracts | API/command/job inputs, outputs, validation, compatibility, error semantics |
| Application operations | Use-case orchestration, preconditions, outcomes, side effects |
| Domain behavior | Business rules, invariants, lifecycle, calculations from approved sources |
| Authorization | Server-side actor, tenant, ownership, role, and action enforcement |
| Data lifecycle | Creation, update, correction, archival, deletion, history, ownership |
| Transactions and retries | Observable business outcomes under duplicate requests, retries, partial failure, and conflicts |
| Background processing | Triggering, scheduling, status, deduplication, failure, replay, and completion |
| Outputs and events | Emitted events, reports, notifications, status updates, downstream effects |
| Integrations | External contracts, mapping, rejection, timeouts, reconciliation, compensation |

## 4. Functional review dimensions

Consider whether each exposed operation has sourced preconditions, actor rules, validations, expected outcomes, and error behavior. Trace material operations from entry point through application/domain behavior to observable state or output. Verify business invariants at the enforcement boundary. Inspect idempotency and retry behavior when duplicates could cause duplicate business effects. Examine concurrency only where it can change a business outcome.

Do not equate a handler's existence with successful execution. Distinguish application-level functional behavior from deeper database or infrastructure guarantees.

## 5. Typical evidence sources and claim boundaries

| Evidence source | May support | Cannot prove alone |
| --- | --- | --- |
| API schema/OpenAPI/contract | Declared interface | Actual handler behavior or compatibility in production |
| Handler/application/domain code | Implemented logic and control paths | Runtime success, persistence outcome, or complete requirement coverage |
| Unit tests | Covered rules and branches under test conditions | Database transaction behavior or end-to-end integration |
| Integration/E2E results | Executed service and dependency scenarios | Unexecuted environments, loads, or failure classes |
| Migrations/schema/constraints | Declared persistence shape and constraints | Correct business behavior for every operation |
| Logs/events/audit records | Observed operation outcomes for sampled executions | General correctness beyond sampled records |
| Worker/queue fixtures and runs | Tested asynchronous processing cases | Delivery guarantees or all concurrency behavior without targeted evidence |

## 6. Scenario prompts

Consider, when required: valid/invalid requests, missing related entities, duplicate request, conflicting update, unauthorized actor, cross-tenant access, state-transition rejection, concurrent actions, timeout, partial completion, external rejection, retry/replay, cancellation/correction, worker crash/restart, and reconciliation.

## 7. Integration and external dependencies

Map inbound and outbound contracts, data ownership, identifiers, versioning, state semantics, failure translation, replay, and recovery. Distinguish the source system's business decision from the local service's representation.

## 8. Profile limitations and non-goals

This profile does not by itself prove database isolation, performance, security certification, deployment readiness, observability sufficiency, backup/recovery, or operational resilience. Refer those to specialized reviews while reporting functional effects evidenced in scope.

## 9. Report additions

Include an operation-to-outcome trace table: entry point → application/domain rule → persistence/event/output → scenario/test evidence.

## 10. QA coverage

`QA-12`, `QA-18`.

## 11. Change history

| Version | Date | Change | Reviewer |
| --- | --- | --- | --- |
| 1.0.0 | 2026-12-18 | Initial reviewed profile | functional-auditor maintainers |
