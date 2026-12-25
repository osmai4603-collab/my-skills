> **Historical record — v2.3 and earlier.** This report describes the removed Go Runtime pilot and is retained only for provenance. It is not an execution path, requirement, or acceptance claim for v2.4.0.

# Pilot Runtime Evidence

**Status:** TEMPORARY LOCAL PILOT EXECUTED / REAL SKILL APPROVAL BLOCKED
**Environment:** Non-production only.

## Pilot eligibility rule

Only two or three skills may be enabled after their package, capability and independent evaluation evidence are complete. Every other registry entry remains disabled.

## Mandatory records

- Exact registry revision and endpoint declarations.
- Approval reference binding each run to an authority.
- Complete adapter contract and idempotency evidence.
- Dependency-order and write-set serialization output.
- Retry, cancellation and crash/recovery observations.
- Audit log and OTel correlation identifiers.
- Independent evaluator and Security Reviewer signatures.

## Current result

No approved live pilot candidate has been executed through the Runtime. The existing Runtime unit and race tests are implementation evidence only, not a pilot acceptance result.

As of 2026-12-22, a temporary mechanical Pilot was exercised using the Runtime's `test.skill-a`/`test.skill-b` HTTP adapter test. It verified dependency order, dispatch, persistence and journal recovery, but it does not execute real system-requirements/domain-modeling skill behavior.

Both real foundational pilot candidates remain outside the canonical trusted runtime registry: `draft` / `not_assessed` / disabled. Temporary completion does not authorize production use. Independent evaluators, real adapters and approval signatures remain required.
