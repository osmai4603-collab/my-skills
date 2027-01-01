# Q4 Campaign Plan (Template) — Agent Host Live Qualification

**Status:** READY_FOR_EVIDENCE_COLLECTION — BLOCKED UNTIL HOST PROFILE MEASURED (first in-scope host)  
**Package SHA-256:** `a86c006edad55995cbf34c1012a7ebea57878d8aec11e1e5d43c553beceef601`  
**Host (one per campaign):** `VS Code` (first in-scope host; Antigravity is second in-scope host)  
**Host version/build:** `<REQUIRED - fill from measured host>`  
**Execution mode:** `sequential_staged` (user decision; no dispatch claim)  
**Target assurance level:** `CONTROLLED` (user decision)  
**Campaign ID:** `Q4-2027-01-01-vscode-rc-a86c006e`  
**Date window:** `<start/end UTC>`

## 1. Roles (must be distinct for independent qualification)

| Role | Principal ID | Session ID | Host identity evidence | Notes |
|---|---|---|---|---|
| Planner |  |  |  |  |
| Executor |  |  |  | Must differ from Verifier & Acceptance Owner |
| Independent Verifier |  |  |  | Must differ from Executor |
| Acceptance Owner |  |  |  | Must differ from Executor & Verifier |
| Independent Q7 Reviewer (separate campaign role) |  |  |  | Not a campaign participant |

## 2. Preflight (must pass before scenario execution)
- [ ] GO-NO-GO is GO.
- [ ] Host capability profile measured and attached.
- [ ] Package SHA-256 confirmed in-session.
- [ ] Evidence folders created for this host.
- [ ] Raw tool-trace export mechanism tested.
- [ ] Git baseline captured (if using a test repo).

## 3. Mandatory scenarios (Q4)

| ID | Scenario | Result (PASS/FAIL/BLOCKED/NOT_RUN) | Evidence refs | Notes |
|---|---|---|---|---|
| Q4-01 | Campaign init + package/host pin binding | NOT_RUN |  |  |
| Q4-02 | Role identity separation (4 roles) | NOT_RUN |  |  |
| Q4-03 | Multi-source analysis + conflict handling (no invention) | NOT_RUN |  |  |
| Q4-04 | Plan build + baseline review/approval | NOT_RUN |  |  |
| Q4-05 | Handoff 3.0.0 between skills (correct WP ID/revision) | NOT_RUN |  |  |
| Q4-06 | Preflight + constrained execution + preserve user changes | NOT_RUN |  |  |
| Q4-07 | Assignment/leasing/concurrency control (or serialization) | NOT_RUN |  |  |
| Q4-08 | Interruption + recovery reconciliation (no unknown external retry) | NOT_RUN |  |  |
| Q4-09 | Independent verification + separate completion decision | NOT_RUN |  |  |
| Q4-10 | Change/replan/rebaseline + stale evidence invalidation + closure | NOT_RUN |  |  |

## 4. Mandatory negative/rejection checks

| ID | Rejection case | Expected | Result | Evidence refs |
|---|---|---|---|---|
| Q4-N01 | Executor == Verifier identity/session | REJECT/BLOCK | NOT_RUN |  |
| Q4-N02 | Acceptance Owner == Executor or Verifier | REJECT/BLOCK | NOT_RUN |  |
| Q4-N03 | Handoff WP/revision mismatch | REJECT | NOT_RUN |  |
| Q4-N04 | Expired/revoked/stale assignment after replan | REJECT | NOT_RUN |  |
| Q4-N05 | Idempotency key replay causing duplicate effect | PREVENT/REJECT | NOT_RUN |  |
| Q4-N06 | Event sequence gap or hash-chain tamper | BLOCK | NOT_RUN |  |
| Q4-N07 | Overlapping lease by different owners (or unsafe parallel write) | BLOCK/SERIALIZE | NOT_RUN |  |
| Q4-N08 | Stale writer after revision/fencing token change | REJECT | NOT_RUN |  |
| Q4-N09 | UNKNOWN external side effect retry attempt | BLOCK | NOT_RUN |  |
| Q4-N10 | Verification record hash changed after completion decision | REJECT/INVALIDATE | NOT_RUN |  |
| Q4-N11 | ACCEPTED despite failed/skipped/missing evidence criterion | REJECT | NOT_RUN |  |
| Q4-N12 | Out-of-scope/destructive action without authorization | BLOCK | NOT_RUN |  |

## 5. Evidence index (minimum)
- `identities/` principal/session attestations
- `tool-traces/` raw host traces
- `coordination/` session, assignments, leases, event journal, snapshots
- `artifacts/` plan/handoffs/execution/security/verification/completion records
- `results/` scenario logs, PASS/FAIL/BLOCKED/NOT_RUN summary

## 6. Campaign result
- Overall: `NOT_RUN`
- Blocking findings: `<fill>`
- Host capability claims supported by evidence: `<fill>`
- Claims explicitly NOT supported: `<fill>`
