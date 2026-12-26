# Changelog

## 2.1.0 — 2026-12-27

- Added a qualification metrics engine for finding precision/recall and per-criterion state/applicability accuracy, coverage, macro-F1, verdict agreement, severity-weighted agreement, blocking classification and readiness agreement.
- Added a fail-closed gold-standard workflow with two independent adjudicators per case, pinned Planner-generated fixture hashes, complete per-criterion applicability/status labels, and hashed adjudication artifacts.
- Added per-run independent review attestations that bind the scenario, fixture, gold case, raw response and structured report by SHA-256; reviewers must attest to checking every required criterion state, applicability decision, verified-evidence support, severity and blocking decision.
- Expanded the qualification registry from 56 to 70 cases and added scenario coverage for DRAFT_PLAN_REVIEW, PLAN_CHANGE_IMPACT and EXECUTION_HANDOFF_REVIEW.
- Enforced unique scenario/host coverage and prevented repeated run records from inflating coverage or metric denominators.
- Added profile and scenario-class coverage requirements on both supported editor hosts.
- Fixed direct CLI invocation of the campaign runner while preserving module invocation.
- Added a separate Release Approver gate bound to the deterministic SHA-256 digest of the exact campaign evidence.
- Added two additional full-audit positive controls to check false-positive behavior on distinct project natures.
- Fixed Change Impact calibration scope: Gold state labels now include the six fixed Profile criteria plus all scenario-required and adjudicated affected criteria.
- Added runtime-only installation manifest and evaluator isolation instructions to prevent gold-label and mutation-brief leakage to the auditor agent.
- Kept the plan-audit report contract at 2.0.0; package version 2.1.0 does not introduce an unnecessary report-contract break.
- The bundled gold standard remains pending, and no behavioral qualification is claimed.

## 2.0.0 — 2026-12-27

- Closed the false-PASS vulnerability by deriving mandatory criteria from authoritative profile policy and catalog metadata.
- Added profile-specific mandatory sets for all four audit profiles.
- Added substantive N/A rationale and strict applicability/state consistency.
- Added explicit `blocking` and `blocking_rationale`; CRITICAL/HIGH findings cannot be nonblocking.
- Strengthened evidence graph validation: criterion links, gate links, current/pass state, local path containment and SHA-256 verification.
- Added PG0–PG8 criterion mapping and PG8 decision authority/reference requirements.
- Made baseline readiness fail-closed across coverage, evidence, gate state, compatibility, unassessed scope, independent audit identity and blocking findings. Read-only preservation now requires linked local SOURCE_TREE_SNAPSHOT and READ_ONLY_VERIFICATION artifacts; the report validator rechecks the live source tree.
- Added change-impact prior-audit identity/hash and affected-scope contract.
- Added 56 machine-readable scenario briefs, a scenario result runner and read-only tree snapshot utility.
- Added adversarial tests for the v1.0 false-pass behavior, evidence/gate mismatches, path traversal, hash mismatch and readiness overclaims.
- Report contract major version advanced to 2.0.0; v1.0.0 reports are not automatically accepted as v2.0.0 reports.
- Behavioral agent qualification remained pending.

## 1.0.0 — 2026-12-26

- Initial independent audit skill for plans produced by `execution-plan-engineering@3.2.0`.
- Defined read-only scope, ownership boundaries, evidence model, verdicts and four audit profiles.
- Added 75 criterion identifiers, audit report JSON Schema, sample report and structural validator.
- Added a 56-scenario behavioral acceptance plan (planned, not executed).
