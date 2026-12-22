# Integration Resilience and Retries — Implementation Guidance

## Owner and source of truth
Owns edge resilience configuration, not SLO policy or internal component retries.

Before work, verify: IntegrationTopology@1.0.0; APIContractArtifact@1.0.0; SecurityControlSet@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Obtain timeout/retry/error/rate/idempotency budgets from owners; use bounded backoff/jitter; avoid retrying permanent or unsafe side effects; avoid nested retry amplification; test transient recovery, persistent outage, rate limiting, duplicate delivery and exhausted budget.

## Verification and failure handling
Retry is finite within end-to-end budget; side effects are idempotent or not retried; tests cause no production effects. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
