# Evidence Classification Register — v5.0.0 Release Candidate

**Campaign target:** Execution Plan Engineering Suite v5.0.0  
**Package (pinned):** `execution-plan-engineering-suite-v5.0.0.zip`  
**Package SHA-256:** `a86c006edad55995cbf34c1012a7ebea57878d8aec11e1e5d43c553beceef601`  
**Register date:** 2027-01-01  
**Status:** LIVE CAMPAIGN SCAFFOLD CREATED / NO LIVE Q4-Q7 EVIDENCE YET

## Classification rules
- Only evidence explicitly tied to the pinned package SHA-256 and produced under v5.0.0 normative protocols may be counted for v5.0.0 Q4/Q5/Q6/Q7.
- Historical evidence is retained for context but **excluded** from v5.0.0 qualification decisions.
- Any artifact whose schema/version/identity/binding is ambiguous is `UNUSABLE FOR QUALIFICATION` until re-produced.

## Existing evidence classification

| Path | Evidence type | Version/contract observed | Campaign binding | Valid for v5.0.0 Q4? | Valid for v5.0.0 Q5? | Classification | Notes |
|---|---|---|---|---|---|---|---|
| `qualification-evidence/INDEPENDENT-QUALIFICATION-PROTOCOL.md` | Protocol document | Legacy FIX-011/FIX-012 draft (pre-v5.0.0) | Not tied to pinned RC campaign | No | No | HISTORICAL / NOT NORMATIVE | Marked historical in-file; normative sources listed. |
| `qualification-evidence/independent-agent-host/plan/*` (all files) | Prior agent-host plan/execution/verification artifacts | `schema_version: 1.0.0` verification records; embedded completion decision; no v5.0.0 host identity/trace binding | No package SHA-256 / no host identity attestations / no tool traces | No | No | HISTORICAL / NOT VALID FOR v5.0.0 Q4 | Folder marked with `HISTORICAL-NOT-VALID-FOR-V5.0.0-Q4.md`. Must not be reused. |
| `qualification-evidence/v5.0.0-controlled-role-simulation/*` | Controlled role simulation results | v5.0.0 simulation campaign | Local simulation; not live host | No (simulation only) | No | VALID FOR Q3 SIMULATION CONTEXT ONLY | Supports Q3 claim only; cannot substitute for Q4/Q5. |
| `qualification-evidence/controlled-role-simulation/*` | Older controlled simulation results | pre-v5.0.0 / legacy naming | Not RC-bound | No | No | HISTORICAL / SIMULATION ONLY | Keep for traceability; not v5.0.0 live evidence. |
| `qualification-evidence/v4.8.0-local/*` | Local qualification results | v4.8.0 local | Not RC-bound | No | No | HISTORICAL | Context only. |

## Live v5.0.0 campaign location (Q4-Q7)

All new live evidence for this release candidate must be placed under:
`qualification-evidence/v5.0.0-release-candidate/`

Required minimum before counting any Q4 artifact:
- pinned package SHA-256 recorded (`00-package-pin/`)
- host capability profile measured per host (`02-host-profiles/`)
- identity attestations for 4 roles + principal/session IDs
- host tool traces / dispatch-or-sequential-handoff records
- v5.0.0-schema artifacts (Verification Record 2.0.0 + separate Completion Decision)

## Open classification actions
- [ ] Record actual VS Code host/version/model identity when campaign starts.
- [ ] Record actual Antigravity host/version/model identity when campaign starts.
- [ ] Add per-file hashes to evidence manifest when live evidence is created.
