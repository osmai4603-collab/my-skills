# Changelog

## 4.6.1 — 2026-12-31 — DRAFT / NOT QUALIFIED

### Added
- Parallelism opportunity discovery (`parallelism_opportunities`) and parallel-wave `write_scope` overlap detection (`write_scope_overlaps`) in `assess_plan_quality.py`.
- Human-readable plan documentation (`README.md`, `decisions.md`, `change-log.md`, and per-phase `phases/<phase_id>-*.md`) checks in `validate_contract_bundle.py`, `assess_plan_quality.py`, and `SKILL.md` Section 16.
- Full Context Handoff and Post-Wave Re-anchoring rules in `SKILL.md` Section 25, plus active parallelism evaluation rules in Phase J.

### Fixed
- Corrected Execution Contract schema version reference in `SKILL.md` Section 18 (`1.0.0` -> `1.1.0`).

## 4.6.0 — 2026-12-31 — DRAFT / NOT QUALIFIED

### Added
- Execution Contract 1.1.0 with stable action IDs and typed protected resources.
- TCA Intake 1.2.0 and Execution Record 1.2.0.
- Ed25519 approval attestations and trusted sandbox workspace attestations.
- Segment-aware path policy, symlink denial, output/change binding and Git inventory verification.
- Signed OS filesystem-write audit-log binding, content/hash validation and applied-event comparison with the recorded change set.
- Non-destructive v4.5-to-v4.6 migration guide and security regression tests.

### Fixed
- Removed text-equality as the approval-gate linkage mechanism.
- Applied the same path policy to outputs and change records.
- Closed ambiguous single-star recursive matching and typed-resource ambiguity.

### Qualification boundary
- Package-local security tests are diagnostic software tests only. No live-agent, editor-host, external trust issuer, trusted sandbox or release approval campaign is claimed.
- The v4.5 behavioral campaign is not inherited.


## 4.5.0 — 2026-12-31 — DRAFT / NOT QUALIFIED

### Added
- TCA Execution Intake `1.1.0` with full projection of Execution Contract controls required by Execution Safety.
- Backward-compatible `1.0.0` intake schema retained under `tca-execution-intake-v1.0.schema.json`.
- Cross-skill integration regression suite with 20 positive and adversarial checks.
- Execution Record `approval_refs` traceability and validation for approval-gated actions and explicit scope expansion.
- v4.5.0 behavioral campaign catalog/rubric references and qualification preparation record.

### Fixed
- Rejected path traversal, absolute paths, symlink escapes and unresolved/mismatched contract references in EPE TCA intake generation.
- Detected TCA Intake projection tampering and source contract changes after intake generation.
- Enforced permitted actions, write allow/deny scope, permitted operations, protected resources, output completeness and output digests in Execution Safety Execution Record validation.
- Enforced approval references for actions explicitly gated in the frozen Execution Contract.

### Qualification boundary
- 20/20 local cross-skill contract tests passed individually.
- The behavioral harness and 36-scenario rubric are prepared, but all 36 scenario executions remain `NOT_RUN`; no real planner/reviewer agent pair or trusted sandbox launcher was available in this environment.
- Live execution with Execution Safety remains `NOT_RUN`; synthetic contract tests do not constitute a real agent execution campaign.
- Both skills remain `DRAFT / NOT QUALIFIED`.

## 4.4.0 — 2026-12-28 — HISTORICAL
- Reliability and qualification-completion release focused on evidence authenticity, immutable package identity, Git provenance, sandbox boundaries, direct Verification Record validation and signed release trust.
- See `RELEASE-QUALIFICATION-REPORT-v4.4.0.md`.
