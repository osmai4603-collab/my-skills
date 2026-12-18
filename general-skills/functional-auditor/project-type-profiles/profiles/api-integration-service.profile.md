# API and Integration Service Project Profile

> Profile ID: `api-integration-service`  
> Profile version: 1.0.0  
> Status: Reviewed  
> Compatible skill version: functional-auditor 1.2.x  
> Profile category: Primary / Specialized

## 1. Purpose and intended project shape

For API products, integration adapters, gateways, webhooks, connectors, and services whose main responsibility is
exchanging or translating behavior/data between systems.

## 2. Applicability signals and cautions

Signals include API-first contracts, inbound/outbound connectors, event/webhook handlers, mapping layers, protocol
adapters, and reconciliation jobs. Do not select this profile solely because a backend exposes an API; use
`backend-application` when its primary value is internal business application behavior.

## 3. Scope surfaces

| Surface | Candidate review focus |
| --- | --- |
| Interface contracts | Operation meaning, required fields, error semantics, version and compatibility |
| Mapping | Identifier, enum, status, unit, precision, and semantic transformations |
| Ownership | Source of truth, authoritative decision, and responsibility per field/entity |
| Delivery behavior | Duplicate, replay, ordering, idempotency, retry, and dead-letter behavior where specified |
| Synchronization | Status convergence, update/cancel/reverse semantics, and conflict handling |
| Reconciliation | Detecting missing, duplicated, rejected, or divergent records |
| Recovery | Compensation, manual intervention, replay safety, and operator-visible outcome |

## 4. Functional review dimensions

Trace representative business messages in both directions where applicable. Verify that mappings preserve meaning, not
just field shape. Establish the approved behavior for retries, duplicate messages, event ordering, partial success,
version changes, and conflict resolution. Do not assume exactly-once delivery or a particular consistency model unless
documented and evidenced.

## 5. Typical evidence sources and claim boundaries

| Evidence source | May support | Cannot prove alone |
| --- | --- | --- |
| OpenAPI, AsyncAPI, schemas, partner specifications | Declared contract and version | Real partner behavior or runtime compatibility |
| Mapping code/configuration | Implemented field and status transformations | Semantic correctness without approved mapping rules |
| Contract/consumer/provider tests | Tested compatibility cases | All production partner variants |
| Message samples and traces | Observed payloads and outcomes | General reliability across all messages |
| Replay/reconciliation reports | Outcomes for sampled or executed runs | Complete loss/duplication absence without scope evidence |
| Retry/dead-letter configuration | Configured handling | Correct business recovery or delivery guarantee |

## 6. Scenario prompts

Consider, when relevant: malformed payload, unknown version, unsupported enum, missing reference, repeated message,
out-of-order update, timeout after remote success, remote rejection, partial acceptance, duplicate webhook, replay,
cancellation/reversal, reconciliation mismatch, and manual resolution.

## 7. Integration and external dependencies

Record system owner, contract version, source-of-truth fields, correlation identifiers, business status mapping,
retry/replay semantics, and escalation owner. Distinguish local test doubles from actual partner/system evidence.

## 8. Profile limitations and non-goals

This profile does not certify network security, availability, throughput, distributed transaction guarantees, or vendor
compliance. It assesses functional contract and outcome behavior supported by evidence.

## 9. Report additions

Include a contract and mapping matrix with source/target fields, meaning, ownership, transformation, error behavior, and
evidence status.

## 10. QA coverage

`QA-06`, `QA-20`.

## 11. Change history

| Version | Date | Change | Reviewer |
| --- | --- | --- | --- |
| 1.0.0 | 2026-12-18 | Initial reviewed profile | functional-auditor maintainers |
