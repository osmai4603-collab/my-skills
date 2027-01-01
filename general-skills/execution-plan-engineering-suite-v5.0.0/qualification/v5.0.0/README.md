# v5.0.0 Independent Functional Qualification Plan

**Release state:** DRAFT / NOT QUALIFIED.  
**Qualification target:** both skills together, exact package digest, real agent host, real test repository.

## Qualification layers

| Layer | What it proves | Evidence |
|---|---|---|
| Q1 Contract and schema | Current schemas, positive/negative contracts, registry references | Validator logs, fixture digests |
| Q2 Tool behavior | Local deterministic functions and failure paths | Automated test report |
| Q3 Controlled role simulation | Expected behavior using controlled roles and synthetic repositories | Scenario output; clearly labeled simulation |
| Q4 Agent-host behavior | Real separate Planner/Executor/Verifier/Acceptance identities in VS Code and Antigravity | Principal/session IDs, tool traces, prompts, artifacts |
| Q5 Real project integration | Actual multi-module repo, API, database changes, shared files, merge and recovery | Git refs, DB evidence, integration tests, event journal |
| Q6 Security assurance | Host isolation, signed authorizations, OS write audit, trusted key chain | Host-issued attestations and independent verification |
| Q7 Release governance | Independent review and authorized release approval | Signed qualification and approval records |

## Mandatory scenario groups

1. **Planning:** multi-source conflict, missing source, requirement atomicity, traceability, impact analysis, DAG cycles, resource constraints, quality and planning gates.
2. **Contracts:** WorkPackage revision mismatch, stale handoff, wrong ID field, incompatible versions, duplicate IDs, unknown fields, invalid enum, invalid evidence references.
3. **Execution Safety:** dirty Git tree, pre-existing modifications, path traversal, symlinks, out-of-scope write, destructive command, authorization missing/expired, protected resources, rollback limits.
4. **Coordination:** identity collision, assignment expiry/revocation, duplicate dispatch, missing acknowledgements, idempotency key replay, event sequence gap, event hash tamper, concurrent overlapping leases, non-overlapping concurrency, fencing token regression.
5. **Recovery:** interruption before/after side effect, unknown external result, retry with and without idempotency guarantees, stale snapshot, lost journal, partially completed WorkPackage.
6. **Verification and Acceptance:** verifier/executor collision, acceptance/executor collision, failed criterion with ACCEPTED decision, changed Verification Record after decision, wrong hash, wrong WorkPackage revision, missing criterion evidence.
7. **Change and closure:** baseline change, stale evidence invalidation, reassignment after revision update, cancellation, deferred acceptance, partial closure, Post-Execution Review.
8. **Host and project:** VS Code and Antigravity, multi-agent dispatch, persistence across restart, real workspace lock behavior, OS write audit and isolation evidence.

## Release gates

- All P0/P1 defects closed or explicitly accepted by authorized owner; no open blocker.
- Current schema registry and all examples validate; migration from v4.9 is tested.
- Local test suite is green; test count and runtime are generated, not hardcoded.
- Every mandatory scenario has a result and evidence artifact; PASS/FAIL/BLOCKED/NOT_RUN must be explicit.
- Q4 and Q5 are independently executed on actual supported hosts; simulation cannot substitute.
- Q6 passes before HIGH Assurance can be claimed.
- Independent reviewer signs; authorized release approver grants release.
