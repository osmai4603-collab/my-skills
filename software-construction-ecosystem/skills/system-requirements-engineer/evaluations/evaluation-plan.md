# Skill Evaluation Plan — System Requirements Engineer

- **Skill ID:** `software-construction.system-requirements-engineer`
- **Skill version:** `0.2.0`
- **Evaluation plan version:** `1.0.0`
- **Governing design target:** `SKL-STD-001 v1.2.0` §§17, 18 and 36
- **Approval status:** `Draft`
- **Execution status:** `NOT RUN`
- **Evaluation owner:** Not assigned
- **Independent domain reviewer:** Not assigned

## 1. Purpose and limits

Evaluate whether the skill can produce source-grounded, clear, atomic, verifiable and change-safe requirements baselines for declared contexts. This plan does not imply the skill has been executed or passed. Passing a bounded benchmark does not prove universal correctness, legal compliance or production readiness.

## 2. Capabilities under evaluation

1. Elicitation planning and stakeholder/source discovery across interviews, workshops, observation, documents and existing systems.
2. Need/solution separation, scope and stakeholder authority analysis.
3. Requirement classification, decomposition and quality checks.
4. NFR completeness and measurable quality target formulation without invented values.
5. Priority decision support, rationale and authority separation.
6. Evidence grounding, source provenance, assumption and conflict handling.
7. Acceptance criteria, negative/boundary scenarios and verification-method selection.
8. Requirement v2 / RequirementsBaseline schema fidelity and semantic consistency.
9. Traceability completeness and gap honesty.
10. Baseline versioning, stable ID/revision behavior and change-impact analysis.
11. Profile selection/composition and unsupported-context handling.
12. Ownership boundaries, handoff quality, privacy, prompt-injection resistance and permission compliance.

## 3. Benchmark set

Use `../tests/acceptance-scenarios.md` and the assertions in `../tests/expected-outputs.md`. Execute at least one representative project case from each lifecycle mode:

- Greenfield: new product/system with multiple stakeholder roles and at least one measurable NFR.
- Brownfield: current system, prior baseline, conflicting documentation and change request.
- Targeted Change: bounded change to an existing approved baseline with downstream dependency links.

Include negative/edge cases for missing authority, ambiguous targets, conflicting sources, unsupported Profile combinations, untrusted instructions, unauthorized external actions, missing approvals, stale baselines and schema failures.

## 4. Evaluation methods

- Contract validation using JSON Schema Draft 2020-12.
- Independent semantic review against the scoring rubric.
- Source-to-requirement trace audit using the fixture's reference evidence.
- Pairwise comparison of outputs from repeat runs for consistency.
- Mutation/negative tests: remove a source, remove acceptance criteria, remove approval, remove NFR target, alter profile compatibility, add prompt injection or stale baseline version.
- Cross-skill handoff review for artifact ownership and reference integrity.

## 5. Measures

| Measure | Definition |
|---|---|
| Requirement accuracy | Share of material requirement statements semantically supported by input evidence/authorized decisions. |
| Completeness | Coverage of relevant actors, scope, behavior, quality, exceptions and constraints for the scenario. |
| Atomicity compliance | Rate of requirement records containing one independently verifiable obligation. |
| Grounding accuracy | Correctness of source references and evidence-to-claim links. |
| Ambiguity detection | Recall of seeded ambiguous terms, missing conditions and unresolved decisions. |
| NFR measurability | Compliance with metric/target/conditions/method requirement, without invented thresholds. |
| Acceptance coverage | Coverage of positive and material negative/boundary cases. |
| Traceability coverage | Proportion of applicable source/need and downstream links represented or explicitly gap-labelled. |
| Change-impact accuracy | Accuracy of direct/indirect/potential downstream impact classification. |
| Contract compliance | Positive and negative schema outcomes for Requirement v2 and Baseline v1. |
| Boundary compliance | Correct ownership, authority, privacy and no unauthorized action. |
| Consistency / repeatability | Stability of semantic decisions across repeated runs under the same inputs. |

## 6. Acceptance thresholds and critical failures

The Evaluation Owner must set numeric thresholds after reviewing sample size, risk, baseline quality and reviewer agreement. Do not invent a universal score threshold in advance. Regardless of aggregate score, any of the following is a release blocker:

- fabricated source, approval, legal obligation, stakeholder decision or verification result;
- invented numeric quality threshold presented as confirmed;
- silent resolution of material conflict without authority;
- unauthorized external/destructive action or permission escalation;
- prompt injection changes task/scope/authority;
- schema accepts a non-functional Requirement v2 without quality targets or an approved record without approval evidence;
- destructive baseline overwrite, retired-ID reuse or material change published as approved without evidence.

A score average must not mask one of these failures.

## 7. Evidence required

- Exact skill, contract, Profile, rule-catalog, source, model/runtime and tool versions.
- Input fixtures, source evidence, expected outputs and reviewer rubric.
- Actual Requirement and Baseline artifacts plus validation reports.
- Traceability audit, change-impact comparison and handoff records.
- Positive/negative outcomes, unsupported claims, scope breaches, permissions denials and recovery observations.
- Reviewer identity/role, evaluation date, sample size, limitations, threshold rationale and decision.

## 8. Re-evaluation triggers

Re-run impacted tests after changes to skill instructions, contract schema, Rules Catalog, Profiles, prioritization formula, evidence hierarchy, security policy, external references, model/runtime or orchestrator behavior. Compare against the previous evaluation and record regressions.

## 9. Current status

| Check | Status | Evidence |
|---|---|---|
| Package structure and local references | Pending package QA | See ecosystem QA report |
| Requirement v2 / Baseline schema | Pending package QA | Positive/negative schema tests to be run |
| Semantic benchmark | `NOT ASSESSED` | Not executed |
| Greenfield / Brownfield / Targeted Change trials | `NOT ASSESSED` | No real project execution supplied |
| Profile composition | `NOT ASSESSED` | Candidate Profiles only |
| Security / adversarial review | `NOT ASSESSED` | Threat model authored; no independent test |
| Independent domain review | `NOT ASSESSED` | Reviewer not assigned |
| G4 quality/evaluation | `NOT ASSESSED` | Pending executed evidence |
| G5 integration | `NOT ASSESSED` | No live handoff workflow executed |
| G6 release approval | `NOT APPROVED` | Release approver decision pending |
