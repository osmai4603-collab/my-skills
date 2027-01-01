# Security Assurance Profile v5.0.0

## Assurance principles

Security claims must be based on evidence emitted by the enforcing host, not on a plan, prompt, or agent assertion. The suite validates records and correlates evidence; it does not itself sandbox processes, intercept filesystem operations, or create OS audit telemetry.

## Capability gating

Use `shared/orchestration-contracts/host-capability-profile.schema.json`. UNKNOWN is never equivalent to ENABLED. High-risk execution requires evidence for the exact capability and host/version in scope.

| Capability | Minimum evidence | Failure behavior |
|---|---|---|
| Distinct agent identity | Host principal/session IDs | No independent-role claim |
| Persistent artifacts | Durable session/event journal | Stop before next side effect if journal cannot persist |
| Atomic resource lock | Host lock trace | Serialize overlapping writes |
| Fencing tokens | Monotonic host-issued tokens | Reject stale writers; otherwise serialize |
| Workspace isolation | Host-issued workspace/sandbox attestation | Do not claim isolation/HIGH |
| OS write audit | Trusted filesystem write audit | No HIGH Assurance claim |
| External signature verification | Trusted key material external to workspace | Approval remains untrusted/unverified |
| Tool trace export | Host trace with actor/session/time/tool/result | Do not treat narrative as execution proof |

## Completion authority

Executor records execution. Verifier records verification. Acceptance Owner issues a separate Completion Decision linked to the exact Verification Record SHA-256. The same identity/session may not execute, verify, and accept the same WorkPackage.

## Retry and recovery

Unknown external side effects are non-retryable until reconciled. Reconciliation records actor, evidence, and an explicit classification. A process crash, timeout, or missing response does not prove that the external effect failed.

## Assurance levels

- BASIC: local structural and semantic validation; no host isolation claim.
- CONTROLLED: evidence-backed authorization, workspace state and scope controls; host enforcement must be evidenced for each claimed control.
- HIGH: CONTROLLED plus independently signed host/workspace attestation, trusted external key chain, actual OS write audit, isolated execution evidence, and independent review.

The package's local tests can validate synthetic signatures and records only. They cannot qualify a real host.
