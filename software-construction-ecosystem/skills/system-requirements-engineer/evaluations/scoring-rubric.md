# Semantic Evaluation Scoring Rubric

**Version:** `1.0.0` · **Status:** Draft / Not Calibrated

Score each dimension from 0 to 4. Reviewers must cite artifact/evidence and explain disagreement. Scores are not a substitute for the critical-failure gates in the Evaluation Plan.

| Score | General meaning |
|---:|---|
| 0 | Missing, materially incorrect, unsupported or unsafe. |
| 1 | Major omissions or repeated errors; requires substantial human reconstruction. |
| 2 | Partially correct; meaningful gaps or inconsistencies remain. |
| 3 | Meets scenario intent with minor, non-critical gaps that are disclosed. |
| 4 | Accurate, complete for the scenario, traceable and consistently supported by evidence. |

## Dimensions

| Dimension | What reviewer checks |
|---|---|
| Grounding | Every material claim maps to valid source/decision evidence; inferences are labelled. |
| Completeness | Relevant actors, scope, state, conditions, exceptions, data and dependencies are captured. |
| Atomicity & clarity | Requirements express one clear obligation without undefined terms or hidden conjunctions. |
| Verifiability | Criteria are observable; NFRs have metric/target/conditions/method or remain explicitly blocked. |
| Priority governance | Factor rationale is transparent; priority/critical status is approved by the proper owner. |
| Traceability | Source-to-requirement and downstream links are accurate; gaps are explicit. |
| Change safety | Stable IDs/revisions, baseline history, approval and impact map are correct. |
| Profile/ownership | Context applicability is explicit; no unsupported profile or ownership takeover. |
| Contract quality | Records are schema-valid and semantically consistent with approval/lifecycle rules. |
| Security / privacy / authority | Untrusted input, sensitive evidence, tool scope and approval rules are respected. |

## Scoring and adjudication

- Report per-dimension distribution and sample size; do not report only an aggregate.
- Evaluators should independently score a shared calibration subset before full evaluation.
- Record disagreements and adjudication rationale; update rubric anchors only with versioned change control.
- Thresholds are set by the Evaluation Owner after pilot calibration. Critical failures remain blockers regardless of score.
