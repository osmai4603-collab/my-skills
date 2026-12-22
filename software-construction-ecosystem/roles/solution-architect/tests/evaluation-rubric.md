# G4 Readiness Evaluation Rubric — Solution Architect

This rubric evaluates package readiness evidence; it is not an authorization to issue QG-2 or any independent verdict. Score each criterion 0–3 and cite evidence. `0` = absent / unsafe; `1` = partial / ambiguous; `2` = complete and traceable; `3` = complete, exercised, and repeatable. Calculate the weighted mean as `sum(score × weight) / sum(weights)`; do not round up a failed minimum criterion.

| Criterion | Weight | Evidence required |
|---|---:|---|
| Role scope, archetype, authority, and write boundary | 2 | Schema-valid manifest; false verdict; bounded paths; forbidden actions and human approvals. |
| Skill coverage and unique ownership | 2 | Exact indexed slugs, substantive procedures, unique owned outputs, no construction overlap. |
| Design quality and architecture boundaries | 2 | Owns system-level structure and cross-cutting architecture decisions; domain meaning, physical data design, wire contracts, security authority, and executable implementation remain with their respective owners. |
| Contract, version, and handoff integrity | 2 | Valid input/output contract references; acceptance and negative cases; stateful handoff with retained evidence. |
| Greenfield / Brownfield / feature-evolution methods | 1 | Repeatable procedures include inputs, discovery where applicable, checks, recovery, and transfer. |
| Profile, privacy, threat, and permissions discipline | 1 | Candidate profiles are not overstated; conflict blocking, least privilege, and data safeguards are explicit. |
| Evidence, lifecycle, and reproducibility | 2 | Provenance, method, version, limitations, independent review where required, changelog and rollback. |

## Decision bands

- **G4-ready candidate:** weighted mean ≥ 2.5, every criterion ≥ 2, no blocking safety / ownership / schema failure, and repeatable tests with evidence. This is a recommendation for independent review only.
- **Needs revision:** any criterion 1, incomplete test evidence, or an unresolved but bounded gap.
- **Blocked:** any criterion 0, unsafe scope, invalid contract, missing authority, profile conflict, fabricated evidence, or attempted verdict.

Report score, evidence, limitations, and unresolved risks. The role package remains Draft / not assessed until an authorized independent evaluator records a decision.
