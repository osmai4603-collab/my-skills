# Decisions Required for Q4 GO (blocking)

Package SHA-256: `a86c006edad55995cbf34c1012a7ebea57878d8aec11e1e5d43c553beceef601` (pinned).  
Current gate: **NO-GO** (`03-q4-agent-host/GO-NO-GO.md`).

Provide these decisions/evidence to proceed:

1. **Scope (in-scope hosts):** VS Code / Antigravity / both. Any excluded host must be named explicitly.
2. **First host to run Q4:** VS Code or Antigravity.
3. **Target assurance level:** BASIC / CONTROLLED / HIGH.
4. **Execution mode:** `sequential_staged` (default when dispatch not proven) or `host_dispatched_multi_agent` (only with dispatch+distinct identity evidence).
5. **Provenance closure:** confirm source commit/build command/dependency locks for the pinned ZIP, or rebuild and repin.
6. **Measured host capability profile (first host):** complete `02-host-profiles/<host>-host-profile.json` with evidence refs for all 10 capabilities.
7. **Role identities (4):** Planner, Executor, Independent Verifier, Acceptance Owner — distinct principal/session IDs with host evidence.
8. **Governance identities:** independent Q7 reviewer and authorized release approver (separate from campaign participants).
9. **Q5 reference project candidate:** real multi-module repo (API + DB migration + shared files + tests), isolated/non-production, approved for qualification.

## What I can do immediately after you answer
- Mark GO for the selected host (only) and instantiate the campaign record.
- Generate role-specific prompts/checklists for Q4-01..Q4-10 and the rejection cases.
- Validate/organize returned evidence against the v5.0.0 contracts and produce the campaign result summary.

## What I cannot do from this session
- Run live VS Code/Antigravity agent-host sessions, issue host-native identities, or export host/OS audit traces.
- Grant Q4/Q5/Q6 PASS or release approval.
