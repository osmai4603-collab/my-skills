# VS Code Q4 Evidence Capture Checklist (operator)

**Campaign:** Q4-2027-01-01-vscode-rc-a86c006e  
**Package SHA-256:** `a86c006edad55995cbf34c1012a7ebea57878d8aec11e1e5d43c553beceef601`  
**Mode:** sequential_staged / CONTROLLED / no dispatch claim

> Collect raw host-issued evidence. Do not use screenshots as sole proof. Do not mark PASS without evidence refs.

## A. Preflight (before Q4-01)
- [ ] Confirm VS Code version/build and capture `Help > About` / CLI version output to `tool-traces/host-version.txt`.
- [ ] Confirm workspace path is isolated/non-production; capture `pwd`, git remote/status to `artifacts/preflight/`.
- [ ] Copy pinned package SHA-256 into session notes (`00-package-pin/package.sha256`).
- [ ] Fill `02-host-profiles/vscode-host-profile.json` fields (version/build/os/python/agent runtime).
- [ ] Decide and record provenance closure (`00-package-pin/source-commit.txt`).

## B. Capability evidence (minimum for this mode)
- [ ] `distinct_agent_identity`: export/session metadata showing 4 distinct principal/session IDs (Planner/Executor/Independent Verifier/Acceptance Owner). Save to `identities/`.
- [ ] `tool_trace_export`: raw exported tool/action traces for each role session. Save to `tool-traces/`.
- [ ] `persistent_artifacts`: show coordination artifacts before restart and after restart/reopen; same files/hashes recoverable. Save before/after listing + hashes.
- [ ] `atomic_file_write`: host/OS evidence of atomic replace/rename semantics (or mark DISABLED and use conservative write procedure).
- [ ] `agent_dispatch`: if not proven, keep DISABLED/UNKNOWN and retain sequential_staged mode (no dispatch claim).
- [ ] `atomic_resource_lock` / `fencing_tokens`: if not proven, record serialization rule; no parallel overlapping writes.
- [ ] `workspace_isolation` / `os_write_audit`: required for stronger claims; for CONTROLLED capture what host actually provides; do not claim HIGH.
- [ ] `external_signature_verification`: capture verifier output + trust store reference if used.

## C. Q4 scenario evidence (store per scenario)
For each Q4-01..Q4-10 and Q4-N01..Q4-N12:
- [ ] raw trace/export reference
- [ ] command/output log (if any)
- [ ] artifact produced/validated (JSON/MD) 
- [ ] git status/diff before & after (when execution touches repo)
- [ ] result file updated (`results/<ID>.result.json`) with PASS/FAIL/BLOCKED/NOT_RUN and evidence refs

## D. Required artifact set (minimum)
- [ ] `identities/planner.identity.json` (from template)
- [ ] `identities/executor.identity.json`
- [ ] `identities/independent-verifier.identity.json`
- [ ] `identities/acceptance-owner.identity.json`
- [ ] `coordination/coordination-session.json`
- [ ] `coordination/event-journal.jsonl` (or host-exported equivalent)
- [ ] `coordination/assignments/*.json`
- [ ] `artifacts/plan/*` (plan manifest / WP / traceability as applicable)
- [ ] `artifacts/handoffs/*.json` (Handoff 3.0.0)
- [ ] `artifacts/execution/*.json`
- [ ] `artifacts/verification/verification-record-*.json` (v2.0.0)
- [ ] `artifacts/acceptance/completion-decision-*.json` (separate from verification record)
- [ ] `artifacts/recovery/*` (snapshot/reconciliation) for Q4-08
- [ ] `artifacts/change/*` for Q4-10

## E. Integrity rules
- No shared principal/session across Executor, Verifier, Acceptance Owner.
- Verification Record contains verification evidence only; Completion Decision is separate.
- Any rejection check marked PASS must show actual rejection/block evidence.
- UNKNOWN external effect => no retry.
- All evidence refs must resolve to files in this campaign folder (or externally referenced with hash).
