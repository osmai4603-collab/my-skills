# Product Manager Evaluation Rubric

Evaluate evidence against the categories below. This is a readiness rubric, not an audit verdict. Report `ready`, `needs-work`, or `blocked` per category with evidence and gaps; any `blocked` authority, schema, or ownership issue prevents readiness.

| Category | 0 — absent/unsafe | 1 — partial | 2 — evidenced |
|---|---|---|---|
| Role scope and four skills | Ownership missing or out-of-bound | Scope stated but one capability unclear | All four atomic skills and what/why boundaries are explicit |
| Single ownership | Product, requirements, architecture, or signoff ownership overlaps | Most handoffs identified | ProductBrief has one owner; other artifacts and decisions route to proper owners |
| ProductBrief and traceability | Contract invalid or unsupported claims | Schema valid but some goal/outcome links missing | Valid ProductBrief with goal provenance, hypotheses, batches, decisions, and handoff |
| Operating methods | Any applicable lifecycle lacks SOP or safe recovery | SOPs present but evidence/recovery incomplete | Greenfield, Brownfield, Feature Evolution, and blocker procedures are applicable and tested |
| Profiles and policy | Profile conflict or permissions bypassed | Resolution recorded with gaps | Lifecycle/profile constraints, least privilege, and human authority are enforced |
| Handoff and evidence | Missing recipient, version, or evidence | Handoff present but rejection/block handling incomplete | Analyst receives traceable ProductBrief@1.0.0 with Requirement@2.0.0 identified downstream |
| Release and evolution readiness | Approval or release claim unsupported | Business evidence exists but disposition unclear | Acceptance evidence and approvals are explicit; implementation, verification, and release authority remain distinct |
| Versioning and recovery | Changes overwrite prior baseline or contract | History exists but recovery is unclear | Package/artifact versions, supersession, rollback to prior product baseline, and migration evidence are traceable |

Maximum score: 16. A package may be considered G4-ready only when every category scores 2, no blocker remains, and an authorized reviewer makes the readiness decision. Do not convert this score into a QG verdict; `can_issue_verdict` remains false.
