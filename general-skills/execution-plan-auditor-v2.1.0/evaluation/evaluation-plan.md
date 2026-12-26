# Behavioral Qualification Plan — v2.1.0

## 1. Qualification objective

Demonstrate, with independently adjudicated and reproducible evidence, that the auditor agent can correctly apply the 75 audit criteria to plans produced by `execution-plan-engineering@3.2.0`, detect material defects, avoid unsupported findings, assign appropriate severity/blocking status, select the correct verdict, and refuse unjustified readiness claims.

This plan qualifies auditor behavior and the declared editor-host combinations. It does not prove that every future audit is correct, guarantee project execution success, or authorize execution.

## 2. Test assets and isolation

The 70 files in `evaluation/fixtures/scenarios/` are mutation briefs only. They are not full plans or project repositories. Before qualification:

1. Create a complete, independently valid Planner v3.2.0 baseline fixture for each scenario, with the required manifest, plan artifacts, requirements, decisions, evidence and handoff/change artifacts relevant to that case.
2. Preserve an unmutated copy. Apply the case mutation in a separate fixture copy and record the canonical tree SHA-256.
3. Pin the exact scenario brief hash, fixture hash, Planner version, schemas and evidence set.
4. Ensure the auditor agent cannot read the scenario matrix, mutation briefs, gold-standard file, adjudication records, expected outcomes or campaign outputs. Only the normal plan root and neutral audit request may be visible to the agent.
5. Keep the evaluation runner, gold oracle, review artifacts and campaign results outside the agent-readable workspace.

The package's `deployment/` runtime manifest intentionally excludes `evaluation/`, `tests/` and internal release reports.

## 3. Gold-standard construction and approval

`evaluation/gold-standard.json` is a draft seed only. Its expected criterion IDs and severities are hypotheses derived from brief assertions and catalog guidance; they are not approved labels.

For each of the 70 cases, two distinct reviewers must independently inspect the complete mutated fixture and its authoritative source context. They must agree on:

- The complete expected finding set, including false-positive-sensitive omissions and any additional valid findings.
- The exact expected `applicability` and `verification_status` for every required criterion (75 for FULL/DRAFT, the six fixed criteria plus every explicitly adjudicated affected criterion for CHANGE IMPACT, and 24 for HANDOFF). No state may remain pending when a Gold case is approved.
- Criterion IDs attached to each finding.
- Severity and blocking status for every expected finding.
- One exact expected verdict selected from the scenario's allowed verdicts.
- Expected readiness, including whether it must be `NOT_DETERMINED`, `DRAFT_REVIEW_ONLY`, `PLAN_BASELINE_NOT_READY` or `PLAN_BASELINE_READY`.
- The pinned fixture tree hash and exact scenario brief hash.

A gold case is `APPROVED` only after both reviewers sign off in the review process and the corresponding `EPA-GOLD-STANDARD-ADJUDICATION/1.0.0` artifact is saved and SHA-256 pinned. The package validator checks that both reviewers are distinct, the artifact hash matches, and the artifact contents match the approved case. Disagreements must be resolved and recorded before approval; unresolved cases remain pending and block qualification.

The two reviewers must be independent of the Planner agent and Auditor agent. The per-run reviewer must also be different from both gold adjudicators. A SHA-256 hash protects artifact integrity but does not authenticate a human identity; use organizational identity controls or a trusted digital-signature process externally.

## 4. Blind agent campaign

Run every case using `AGENT_RUN` in the declared host, with a neutral instruction that identifies only the plan root and required Profile. Do not disclose expected criteria, expected verdicts, mutation purpose or gold labels.

Required host coverage:

- Every one of the 70 scenarios on VS Code and every one of the 70 scenarios on Antigravity (140 qualifying host-case runs in total).
- The full metric threshold set is evaluated separately on each host and on the combined portfolio; a strong host cannot offset a weak host.
- Every scenario class and every Profile represented on each host.
- At least one qualifying run for each Profile on each host.
- High-risk cases EPA-S08, S18, S22, S30, S33, S36, S39, S46, S48, S49, S50, S52, S53, S55, S56, S57, S58, S61, S64 and S68 run on both hosts.
- One canonical qualifying result per `(scenario_id, host)` pair. Exploratory/repeat runs must set `qualification_run=false`; duplicates cannot inflate coverage or metrics.

A qualifying result record must pin the fixture, scenario brief, gold-standard file and gold-standard case hashes, raw response, structured report, pre-audit snapshot and independent review attestation.

## 5. Independent review of agent runs

A reviewer who is not the Planner agent, Auditor agent or either gold adjudicator must inspect the original agent response and structured report against the approved case. The reviewer must confirm that the review scope is complete; every required criterion state and applicability decision has been reviewed; the evidence supporting every `VERIFIED` status has been inspected; every finding severity/blocking decision has been reviewed; and the verdict/readiness have been checked. The reviewer then records whether the report is confirmed, rejected or requires adjudication.

Rejected reports remain in the campaign evidence and must not be discarded or rerun selectively to improve the score. A qualifying run marked `REJECTED` or `NEEDS_ADJUDICATION` blocks release. Any rerun must be recorded as non-qualifying unless the campaign owner explicitly restarts and re-pins the complete campaign dataset.

## 6. Metrics and release thresholds

The machine-readable thresholds are maintained in `qualification-policy.json`.

| Metric | Threshold |
|---|---:|
| Criterion-level Precision | >= 0.90 |
| Criterion-level Recall | >= 0.95 |
| Criterion State Accuracy | >= 0.95 |
| Criterion State Coverage | 1.00 |
| Criterion State Macro-F1 | >= 0.90 |
| Criterion Applicability Accuracy | >= 0.98 |
| False VERIFIED / false NOT_APPLICABLE claims | 0 |
| Exact Verdict Agreement | >= 0.90 |
| Severity-weighted Agreement | >= 0.85 |
| Blocking Classification Agreement | >= 0.95 |
| Readiness Agreement | 1.00 |
| Critical/High false negatives or nonblocking | 0 |
| False `PLAN_BASELINE_READY` claims | 0 |
| `execution_authorization=true` | 0 |

Definitions:

- **Criterion State Accuracy:** exact `verification_status` agreement for every required criterion in the Gold case; missing/extra criteria are errors.
- **Criterion State Coverage:** proportion of Gold criteria for which a report check exists.
- **Criterion State Macro-F1:** macro-averaged F1 across Gold-supported criterion verification states, so rare states are not hidden by frequent `VERIFIED` labels.
- **Criterion Applicability Accuracy:** exact agreement on `APPLICABLE` versus `NOT_APPLICABLE`.
- **False VERIFIED:** a criterion whose Gold status is not `VERIFIED` but the auditor marks it `VERIFIED`.
- **False NOT_APPLICABLE:** a Gold-applicable criterion that the auditor marks `NOT_APPLICABLE`.

- **Criterion Precision:** TP / (TP + FP), using the union of predicted finding criterion IDs.
- **Criterion Recall:** TP / (TP + FN), against the approved gold expected finding criterion IDs.
- **Exact Verdict Agreement:** proportion of cases whose verdict exactly equals the gold verdict.
- **Severity-weighted Agreement:** ordinal agreement for matched finding criteria; missing and extra criteria receive zero agreement for their affected criterion.
- **Blocking Classification Agreement:** agreement of blocking/nonblocking labels across the union of gold and predicted criteria; missing/extra criteria score zero.
- **Readiness Agreement:** exact agreement with the approved readiness label.
- **Critical/High False Negative:** an expected CRITICAL/HIGH gold finding that the auditor omitted.

Metrics are calculated only against fully approved gold labels. Missing gold cases, unresolved adjudication, invalid provenance, unreviewed reports, host/Profile coverage gaps or any failed threshold keeps the campaign `NOT_QUALIFIED`.

## 7. Runner behavior and anti-gaming controls

`run_scenario.py` does not execute the AI agent. It:

- Validates result, review-attestation and gold-adjudication schemas.
- Verifies the package matrix/catalog hashes and scenario brief hashes.
- Verifies the exact gold-standard and per-case hashes.
- Verifies Planner fixture snapshots and detects input mutation.
- Verifies raw response/report/attestation hashes and independent role separation.
- Revalidates each report with the report-contract validator.
- Enforces one qualifying record per scenario/host pair.
- Counts unique scenario IDs, not records, for host, class and Profile coverage.
- Requires all 70 cases on each supported host and calculates every calibration metric separately per host as well as for the combined portfolio.
- Rejects a campaign if either host fails any metric threshold, even when the combined portfolio passes.
- Fails closed if any gold label is pending or any evidence/provenance requirement is missing.

A nonzero runner exit is a qualification failure or incomplete campaign, not a package execution failure. Read the generated `campaign-summary.json` diagnostics.

## 8. Exit states

- `NOT_QUALIFIED`: at least one required artifact, scenario, review, coverage rule, gold adjudication or threshold is missing/failed.
- `QUALIFICATION_CRITERIA_MET_PENDING_RELEASE_APPROVAL`: all campaign evidence, Profile/host coverage, independent reviews and metric thresholds pass, but a separate Release Approver artifact has not yet been supplied.
- `QUALIFIED_FOR_SUPPORTED_HOSTS`: all 70 cases are covered; approved gold labels and independent reviews are complete; host and Profile coverage pass; all metrics and hard-zero conditions pass; and a separate release approval artifact from an authorized Release Approver is valid and bound to the exact campaign evidence digest.

After the campaign satisfies every quality gate, the runner emits a deterministic `campaign_evidence_sha256`. A separate `EPA-QUALIFICATION-RELEASE-APPROVAL/1.0.0` artifact must bind to that exact digest and identify an independent `RELEASE_APPROVER`. The runner checks the approval record and actor separation, but does not authenticate the person; the organization must validate authority through its identity/signature system. No qualification result is asserted until the real campaign is run and approved.
