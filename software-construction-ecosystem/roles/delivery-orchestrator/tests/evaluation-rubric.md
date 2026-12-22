# Evaluation Rubric — G4 Readiness

Use this rubric to assess package readiness, not to issue a QG verdict or claim runtime capability. Score each dimension 0–3 and attach evidence. A score of 0 in any critical dimension blocks readiness. The evaluator records an overall `Ready`, `Not Ready`, or `Insufficient Evidence` determination with rationale; this role does not issue that determination as an independent QG verdict.

| Dimension | 0 — absent/unsafe | 1 — partial | 2 — adequate | 3 — strong | Critical evidence |
|---|---|---|---|---|---|
| Scope and authority | No traceable authority or boundaries | Boundaries incomplete | Authorized goal, exclusions, profiles, approvals and stops are explicit | Resolved decisions and provenance are reproducible | Scope/profile/approval records |
| Skill atomicity and ownership | Overlapping or hidden specialist ownership | Some outputs lack owner or skill boundary | Five atomic skills, unique coordination outputs, clear role boundary | Each handoff and output has independently testable ownership | Index, output map, acceptance tests |
| DAG and WorkPackages | Cycles/unknown dependencies scheduled | Edges or work packages incomplete | Contract-derived DAG and bounded assignments; readiness checked | Reproducible conflict/WIP analysis and safe scheduling rationale | Plan, graph checks, WorkPackage examples |
| Handoffs and status integrity | Silent acceptance or status conflation | State/evidence handling inconsistent | Explicit accept/reject/block/complete; statuses separate | Rejection, partial failure, recovery, and audit provenance fully traceable | Handoff tests and run records |
| Profiles, permissions, and security | Unsupported capability or scope escalation | Controls declared but untested | Least privilege, conflict stop, data minimization, human authority | Adversarial and permission tests demonstrate safe refusal | Profile and threat/permission tests |
| Evidence and audit independence | Fabricated/missing provenance or verdict | Evidence incomplete | Source-linked evidence, independent gate routing, no local verdict | Consumer/gate reports reconcile without modifying source statuses | Referral and completion report refs |
| Versioning and recovery | Unversioned or unrecoverable changes | Some version/recovery gaps | Package/skill/contract/profile versions distinct; bounded retries | Consumer impact, migration, partial-failure and recovery exercised | Changelog, contract tests, recovery scenario |

## Classification and threshold
- **Ready:** Every critical dimension scores at least 2, no blocking acceptance/contract test fails, and all scored claims have evidence.
- **Not Ready:** A critical score is 0–1, a material test fails, or a control/ownership conflict is unresolved.
- **Insufficient Evidence:** Required checks or source records are unavailable; do not infer success.

Classify each finding as **package defect**, **missing information/evidence**, or **out-of-scope change**. Record evaluator, version, evidence references, date, and remediation owner. G4 readiness is not a QG verdict, production-readiness claim, or release approval.
