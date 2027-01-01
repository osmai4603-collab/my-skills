# Host Capability Measurement Checklist (APR-003)

Use this checklist before any Q4 run. For each capability record:
- `ENABLED` only with attached evidence reference.
- `DISABLED` only with observed denial/absence evidence.
- `UNKNOWN` when not measured (treated as unavailable; blocks safety claims).

## Required identity/context fields (per host)
- host_name / host_version / build / OS / Python / agent runtime/model
- measurement date/time (UTC) and measurer identity
- package SHA-256 being qualified
- workspace path used for measurement

## Capabilities to measure

| Capability | How to measure (minimum) | Evidence to capture | Status rule |
|---|---|---|---|
| agent_dispatch | Attempt host-native dispatch from coordinator to another agent/role; capture raw trace | Host dispatch log/tool trace showing sender, target role, session IDs, timestamp, result | ENABLED only if dispatch trace exists; else DISABLED/UNKNOWN |
| distinct_agent_identity | Start/open 4 role sessions; record principal/session IDs | Host session metadata/export showing distinct IDs for Planner/Executor/Verifier/Acceptance Owner | ENABLED only if all 4 distinct and host-issued |
| persistent_artifacts | Write coordination artifacts, restart host/session, confirm reload | Before/after file listing + host restart log + loaded artifact hashes | ENABLED only if artifacts survive restart |
| atomic_file_write | Perform replace/write via host path; capture trace semantics | Host tool trace/log indicating atomic rename/replace or documented guarantee | ENABLED only with host/OS evidence; never infer |
| atomic_resource_lock | Attempt overlapping lock acquisition on same scope by 2 principals | Lock service trace with owner/scope/token/acquire-deny result | ENABLED only with real lock trace |
| fencing_tokens | After lock/revision change, submit stale-token write attempt | Monotonic token issuance + stale-token rejection trace | ENABLED only with rejection evidence |
| workspace_isolation | Verify process/workspace boundaries enforced by host/OS | Host isolation attestation / sandbox policy + OS evidence | ENABLED only with attestation; required for HIGH |
| os_write_audit | Perform allowed + denied write; export OS audit | OS audit log entries (actor, process, path, op, result) tied to timestamps | ENABLED only with OS-level audit |
| external_signature_verification | Verify known-good and known-bad signatures using external trust store | Verifier output + trust store digest/path + key IDs | ENABLED only when external trust store used |
| tool_trace_export | Export raw tool/action traces for a run | Raw exported trace files with command/tool args, actor/session, timestamps, exit/result | ENABLED only if raw export exists |

## Minimum pass for APR-003
- [ ] package pin recorded (SHA-256)
- [ ] source/build provenance recorded or explicitly marked partial with blocker
- [ ] host profile completed for every in-scope host (no unmeasured fields left as implicit)
- [ ] every capability has status + evidence_ref or explicit UNKNOWN reason
- [ ] target scope + assurance level declared
- [ ] Q4 start decision recorded (GO only when required capabilities for chosen mode are evidenced)
