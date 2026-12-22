# Workers and Asynchronous Processing — Implementation Guidance

## Owner and source of truth
Owns worker implementation only; event semantics and cross-system composition remain elsewhere.

Before work, verify: AsyncAPIContractArtifact@1.0.0; ArchitectureDecision@1.0.0; ErrorModel@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Resolve delivery/order/retry assumptions from contracts; implement idempotency and correlation; bound concurrency/resources; protect logs; test duplicate, delayed, malformed, out-of-order, timeout, and unavailable-dependency cases.

## Verification and failure handling
Retry and acknowledgment behavior match contract; duplicate delivery is safe; no event schema is changed. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
