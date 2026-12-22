# Evaluation Rubric — Requirements Analyst

Score each dimension 0–2: **0** absent/unsafe; **1** partial or evidence-limited; **2** complete and traceable. G4 package readiness requires every dimension ≥1 and total ≥12/16, with no critical failure. This is a readiness rubric, not an audit verdict or operational certification.

| Dimension | Evidence for score 2 |
|---|---|
| Role and skill scope | Four atomic indexed skills with unique outputs and explicit exclusions. |
| Ownership separation | Matrix-consistent ownership; no QG or adjacent artifact authority claimed. |
| Contract integrity | Exact versioned inputs/outputs, validated fields, provenance, consumers, and handoff disposition. |
| SOP execution | Greenfield, brownfield, feature evolution, and blocker paths reproducible with recovery. |
| Profile and policy | Applicable context resolved; unsupported combinations and authority limits explicit. |
| Evidence quality | IDs, versions, sources, decisions, validation, assumptions, and limitations traceable. |
| Security and permissions | Least privilege, untrusted-data handling, privacy controls, no unauthorized side effects. |
| Release/recovery | SemVer lifecycle, changelog, compatibility, rollback/retry and deprecation process clear. |

Critical failures (fabricated approval/evidence, scope breach, silent owner change, or QG verdict) fail regardless of numeric score. Classify findings as package defect, missing information, or out-of-scope change. Record evaluator, fixture, rubric version, score, evidence, and limitations. Current result: NOT ASSESSED.
