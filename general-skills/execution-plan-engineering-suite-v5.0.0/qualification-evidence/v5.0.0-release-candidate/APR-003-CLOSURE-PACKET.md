# APR-003 Closure Packet (Next-Step Handoff)

**Package SHA-256 (pinned):** `a86c006edad55995cbf34c1012a7ebea57878d8aec11e1e5d43c553beceef601`  
**Status:** APR-003 PARTIAL / **Q4 NO-GO**  
**This session can do no further Q4 progress** because live host evidence (VS Code/Antigravity identities, tool traces, OS/audit/lock proofs) is external to this workspace.

## Completed (local)
- [x] ZIP pinned by SHA-256 (`00-package-pin/package-pin.json`, `package.sha256`).
- [x] Source/build context recorded as observed/partial (`00-package-pin/source-commit.txt`).
- [x] Q1 bundle validation PASS on pinned extracted ZIP (`01-local-qualification/q1-contract-validation/validate-bundle.txt`).
- [x] Q2 unit tests PASS 151/151 on pinned extracted ZIP (`01-local-qualification/q2-tool-tests/unittest-discover.txt`).
- [x] Host capability profile templates created (all UNKNOWN) for VS Code + Antigravity.
- [x] Capability measurement checklist created.
- [x] Q4 GO/NO-GO gate created (NO-GO).
- [x] Q4 campaign plan + identity/scenario templates created.
- [x] Historical protocol/evidence separated (APR-001/002 local actions).

## Blocking inputs required (human/host-owner action)

### B1 — Provenance closure
Provide one of:
- Signed build attestation binding ZIP SHA-256 to source commit + build command + dependency lock versions; OR
- Rebuild from a pinned commit and confirm SHA-256 match (if different, create new pin and restart affected qualification).

**Update:** `00-package-pin/source-commit.txt` (and `package-pin.json` provenance fields).

### B2 — Scope/assurance decision
Fill and approve: `02-host-profiles/SCOPE-AND-ASSURANCE-DECLARATION.json`
- in-scope hosts (VS Code / Antigravity / both)
- target assurance level (BASIC/CONTROLLED/HIGH)
- execution mode (sequential_staged / host_dispatched_multi_agent)
- named independent Q7 reviewer + authorized release approver

### B3 — Measure first in-scope host (minimum to start Q4 on that host)
Fill the selected host profile (`vscode-host-profile.json` or `antigravity-host-profile.json`) with evidence refs for all 10 capabilities:
`agent_dispatch`, `distinct_agent_identity`, `persistent_artifacts`, `atomic_file_write`, `atomic_resource_lock`, `fencing_tokens`, `workspace_isolation`, `os_write_audit`, `external_signature_verification`, `tool_trace_export`.

**Minimum for sequential staged Q4 (controlled):** evidenced `distinct_agent_identity` + `tool_trace_export` + `persistent_artifacts` (and atomic write evidence where claimed). Unsupported capabilities remain DISABLED/UNKNOWN and constrain claims.

## Immediate next executable step (once B2+B3 for first host are provided)
1. Set GO in `03-q4-agent-host/GO-NO-GO.md` for the selected host only.
2. Copy `03-q4-agent-host/Q4-CAMPAIGN-PLAN-TEMPLATE.md` to `03-q4-agent-host/<host>/Q4-CAMPAIGN-PLAN.md`.
3. Capture 4 role identity attestations (Planner/Executor/Independent Verifier/Acceptance Owner) in `03-q4-agent-host/<host>/identities/`.
4. Run Q4-01..Q4-10 and Q4-N01..Q4-N12, storing raw traces/artifacts under the host folder.
5. Repeat for second in-scope host (separate campaign). Then proceed to Q5.

## Stop conditions (from report)
- Any package change => new SHA-256 + impact-based requalification.
- No HIGH assurance claim without host/OS/trust evidence.
- No dispatch/lock/fencing/isolation claim without evidence.
- UNKNOWN != ENABLED.
