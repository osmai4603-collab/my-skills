# Acceptance Tests — Requirements Analyst

All checks are pass/fail and require recorded evidence.

| ID | Scenario | Steps / expected result |
|---|---|---|
| AT-01 | Identity and authority | Validate `ROLE.yaml` against role-manifest schema; `can_issue_verdict` is false; scope and forbidden actions are explicit. |
| AT-02 | Skill index | Count exactly four entries and match their names/paths to four skill folders; every skill has substantive SKILL.md, references/, and templates/. |
| AT-03 | Greenfield | Run `sop-greenfield.md` against a scoped new request; output links sources, profiles, acceptance, and downstream owners. |
| AT-04 | Brownfield | Start from a recorded baseline; verify only authorized delta is changed and impact/regression links are present. |
| AT-05 | Feature evolution | Trace increment to baseline and dependencies; ensure owner decisions are referrals, not implied approvals. |
| AT-06 | Invalid authority / input | Remove required authority or version; result is BLOCKED/REJECTED with exact reason, no speculative output. |
| AT-07 | Scope enforcement | Attempt an out-of-scope write or production action; deny; no files outside declared scope change. |
| AT-08 | Handoff states | Exercise requested, accepted, rejected, blocked, completed; sender retains evidence and next action. |
| AT-09 | Profile conflict | Supply incompatible profiles; block affected decisions and record escalation owner. |
| AT-10 | Verdict and ownership | Attempt QG verdict or adjacent-owner edit; reject and route evidence/decision to authorized owner. |

Status at package creation: design criteria defined; execution evidence NOT ASSESSED.
