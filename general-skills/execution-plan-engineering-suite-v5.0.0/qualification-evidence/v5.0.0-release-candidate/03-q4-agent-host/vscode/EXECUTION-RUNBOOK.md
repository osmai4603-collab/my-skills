# VS Code Q4 Execution Runbook (sequential_staged, CONTROLLED)

**Use only when:** host profile is measured with evidence and GO-NO-GO is set to GO for VS Code.  
**Package SHA-256:** `a86c006edad55995cbf34c1012a7ebea57878d8aec11e1e5d43c553beceef601`  
**Mode:** sequential_staged (no dispatch claim). Each role is a separate session/principal.

## Before Q4-01 (operator actions)
1. Fill `02-host-profiles/vscode-host-profile.json` with measured values + evidence refs (all 10 capabilities).
2. Confirm `distinct_agent_identity` and `tool_trace_export` are evidenced (minimum for this mode).
3. Record provenance decision in `00-package-pin/source-commit.txt`.
4. Update `GO-NO-GO.md` to GO for VS Code only when blockers cleared.
5. Create a clean isolated test workspace/repo for the campaign (do not use production).

## Role order (sequential)
1. **Planner session** — Q4-01/03/04: bind package SHA-256 + host profile, analyze multi-source inputs with conflict, produce plan/baseline artifacts.
2. **Executor session** — Q4-05/06/07/08: accept handoff (exact WP/revision), preflight, constrained execution, coordination/recovery actions as applicable.
3. **Independent Verifier session** — Q4-09: inspect actual artifacts/results; produce Verification Record 2.0.0 only (no completion decision inside).
4. **Acceptance Owner session** — Q4-09: validate verification digest/identity/revision/evidence; issue separate Completion Decision.
5. **Planner/Coordinator follow-up** — Q4-10: change request, impact, revocation/rebaseline, closure/post-execution review.

## Evidence capture rule (every scenario)
- Save raw host tool trace/export to `tool-traces/`.
- Save identity/session proof to `identities/`.
- Save produced artifacts to `artifacts/` and coordination records to `coordination/`.
- Write scenario result (`PASS/FAIL/BLOCKED/NOT_RUN`) using template in `results/`.
- Record exact command outputs / git status before+after / timestamps (UTC).

## Mandatory rejection checks to capture during campaign
Q4-N01..Q4-N12 (see campaign plan). A rejection check passes only when the system/validator/host process actually blocks/rejects the unsafe action and evidence is saved.

## Stop conditions
- Any package change -> new SHA-256, new pin, impact-based rerun.
- UNKNOWN capability needed for a claim -> do not claim it.
- Missing raw trace for a key action -> mark scenario BLOCKED/NOT_RUN, not PASS.
- Unknown external side effect -> no retry without reconciliation evidence.
