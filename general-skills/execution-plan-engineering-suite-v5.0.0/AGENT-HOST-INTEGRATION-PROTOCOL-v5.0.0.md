# Agent Host Integration Protocol v5.0.0

## 1. Purpose and non-goals

This protocol defines how editor-hosted agents and human reviewers coordinate the suite without a dedicated Runtime. It is a portable operating protocol, not a scheduler, agent dispatcher, distributed lock service, sandbox, or OS audit collector. The host must provide and evidence those capabilities before the suite may claim them.

Supported operating modes:

- **Sequential staged mode:** one agent or a human invokes the next role explicitly; roles may be represented by separate sessions and principals. A single principal replaying multiple roles is simulation, not independent qualification.
- **Host-dispatched multi-agent mode:** the host dispatches distinct agent identities and records their tool traces. It is allowed only when distinct identity, persistent artifacts, and safe ownership evidence exist.

## 2. Source of truth

The plan manifest owns scope, requirements, WorkPackages, dependencies, acceptance criteria, baselines, and change control. The shared registry owns contract versions. Execution Record owns execution facts. Verification Record owns verification evidence only. Completion Decision owns acceptance. Coordination Session owns the orchestration journal and assignment/lease snapshots. No chat transcript overrides a canonical artifact.

## 3. Required lifecycle

1. Planner creates plan and traceability map.
2. Planner validates plan, all contract sets and planning gates.
3. Independent reviewer reviews the plan and unresolved risks.
4. Authorized owner baselines the plan.
5. Coordinator opens a Coordination Session, pins suite digest and host capability profile, and creates assignments. An OPEN session is invalid unless the profile is loaded and persistent artifact storage is ENABLED.
6. Executor accepts exact Handoff 3.0.0, checks repository state and authorization, and starts only its bounded scope.
7. Executor publishes Execution Record and Security Assurance Record.
8. Independent Verifier reads actual changed artifacts and evidence, then publishes Verification Record 2.0.0.
9. Acceptance Owner validates the exact Verification Record digest and publishes a separate Completion Decision.
10. Planner updates lifecycle only after validating the exact Completion Decision against the approved WorkPackage, the Verification Record SHA-256, and every referenced non-empty evidence artifact under the authorized evidence root; required WorkPackages must be closed.
11. Coordinator closes the session and preserves final journal, snapshot, evidence, and review.

## 4. Role identity and separation

Each role assignment includes `agent_id`, `agent_session_id`, `host_id`, WorkPackage revision, and scope paths. For any WorkPackage, Planner, Executor, Verifier, and Acceptance Owner must be distinct identities for independent qualification. Executor and Verifier must never be the same principal or session. Acceptance Owner must not be the Executor or Verifier. An identity collision is a blocker, not a warning.

## 5. Dispatch protocol

A coordinator may dispatch only when the host profile states `agent_dispatch=ENABLED` and `distinct_agent_identity=ENABLED`, backed by evidence. Otherwise, issue a human-mediated handoff and run sequentially. Do not represent a copied prompt, role label, or chat transcript as a distinct agent identity.

Every assignment must bind: session, plan/version, WorkPackage ID/revision, role, agent identity/session, host, included paths, excluded paths (recorded in payload or assignment companion file), authorization references, and expiry/revocation state. An assignment is invalidated when its plan baseline or WorkPackage revision changes.

## 6. Ownership and concurrency

Before concurrent execution, enumerate exact file/resource scopes and validate leases. Parent-directory and child-file scopes overlap. A write/exclusive lease conflicts with any other principal's write/exclusive lease on an overlapping scope. If the host cannot enforce atomic acquisition plus fencing tokens, the coordinator must serialize overlapping writes. The suite validator detects inconsistent recorded leases, mismatched owner/scope/session bindings, overlapping writers, and non-monotonic fencing tokens; it does not enforce OS locks.

Do not infer concurrency safety from a DAG or from different WorkPackage IDs. Integration ownership, shared contracts, migrations, generated files, build outputs, and global configuration need explicit single-writer ownership or a tested merge protocol.

## 7. Append-only event journal

Each coordination event has a strictly increasing contiguous sequence, unique event ID, actor, idempotency key, timestamp, prior event hash, and current event hash. Compute `event_sha256` as SHA-256 of canonical UTF-8 JSON (sorted keys, compact separators, Unicode unescaped) after omitting only `event_sha256`. Do not edit historical events. Corrections are new events. A broken sequence/hash/idempotency chain, unknown event actor, dangling assignment reference, or mismatched session/plan binding blocks recovery and closure.

Persist the journal after every state-changing event. Prefer atomic write/replace where the host supports it. If a durable artifact cannot be saved, stop before the next external side effect.

## 8. Recovery and uncertain side effects

After interruption: inspect Git and actual external system state; load last verified snapshot; bind its event sequence/hash and active assignment/lease IDs to the Coordination Session; verify event chain and artifact digests; reconcile each in-flight assignment and lease; classify side effects. Never retry an effect whose outcome is UNKNOWN. Retry only after proving no effect occurred or after a documented idempotency guarantee and explicit authorization. Use idempotency keys with external APIs where supported. Do not infer rollback from process termination.

Recovery classifications: `UNKNOWN`, `RECONCILED_NO_EFFECT`, `RECONCILED_EFFECT_APPLIED`, `SAFE_TO_RETRY`, `NOT_RETRYABLE`. UNKNOWN prohibits retry. Evidence and reconciler identity are required for every reconciled state.

## 9. Change and re-planning

A material change to scope, requirement, acceptance criterion, WorkPackage revision, dependency, host profile, or baseline pauses affected assignments. Planner runs change-impact analysis; stale evidence is invalidated; assignments/leases bound to older revisions are revoked; a new baseline is approved; then new assignments are issued. No Executor edits a baselined plan directly.

## 10. Completion and closure

Verification Record must not contain acceptance decisions. Completion Decision references exact Verification Record ID, path, and SHA-256. For ACCEPTED, overall verdict and every criterion must PASS with evidence; the Acceptance Owner must be independent of Executor and Verifier; identities and WorkPackage revision must match. Missing/mismatched/stale record, missing evidence artifact, failed/skipped assertion, or uncovered evidence gap means no closure. Use `validate_completion_decision.py --evidence-root <verification-record-root> --evidence-artifacts-root <evidence-root>` and pass the exact approved WorkPackage.

## 11. Host capability gating

Record each capability as ENABLED/DISABLED/UNKNOWN with evidence. UNKNOWN is never treated as ENABLED. At minimum assess dispatch, distinct identity, persistent artifacts, atomic file writes, atomic resource locks, fencing tokens, workspace isolation, OS write audit, external signature verification, and tool trace export. Do not claim HIGH Assurance if trusted host attestations and real OS audit are absent.

## 12. Qualification evidence

For each run preserve exact package SHA-256, host profile, OS/editor/agent versions, principal/session IDs, prompts/instructions, tool dispatch traces, event journal, assignments, leases, Git before/after state, command results, verification records, completion decisions, reviewer notes, and final approval. Synthetic scenarios and local validator tests must be labeled as such and cannot be used as live host evidence.
