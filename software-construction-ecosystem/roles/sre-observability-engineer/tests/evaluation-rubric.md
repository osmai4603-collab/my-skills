# G4 readiness evaluation rubric — SRE Observability Engineer

This evaluates package readiness only, not external certification, skill qualification, or a QG verdict. Score each dimension 0–2: 0 absent/contradictory; 1 documented but incomplete/not demonstrated; 2 complete and supported by traceable evidence. Any false verdict, secret exposure, unauthorized scope, or missing critical owner blocks readiness regardless of score.

| Dimension | Evidence required for 2 |
|---|---|
| Role scope and package completeness | Schema-valid manifest, complete standard layout, narrow permission boundary, lifecycle metadata. |
| Skill atomization and ownership | Exact index/folder match; substantive docs/assets; unique outputs and cross-role ownership boundaries. |
| Contracts and handoffs | Versioned inputs/outputs, real acceptance criteria, schema checks, all states and failure paths tested. |
| Operating methods | Greenfield, Brownfield, feature evolution, and blocker procedures exercised with recovery and scope checks. |
| Profiles, policy, and security | Profile precedence and least privilege demonstrated; injection, privacy, supply-chain, and approval threats tested. |
| Evidence quality | Reproducible traceability, failures/limits, execution-vs-verification distinction, no verdict claims. |
| Release and recovery | Version/changelog accurate; compatibility changes assessed; rollback/retry and deprecation owners clear. |

Report score `/14`, evidence per dimension, blockers, untested scope, and approved next step. “Ready for owner review” requires score 14 and no blocker. This rubric is not certification or independent gate approval.
