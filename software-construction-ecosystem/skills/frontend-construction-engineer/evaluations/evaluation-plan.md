# Skill Evaluation Plan — Frontend Construction Engineer

- Skill ID: `software-construction.frontend-construction-engineer`
- Skill version: `0.1.0`
- Evaluation plan version: `1.0.0`
- Approval status: `Draft`
- Execution status: `NOT RUN`

## Purpose

Evaluate the specific capabilities and limits of this skill against `SKL-STD-001 v1.2.0` section 36. This plan does not imply the skill has been evaluated.

## Capabilities under evaluation
- UI behavior accuracy: scenario-based expected-state comparison for critical user flows.
- API contract fidelity: validate generated/manual client bindings against approved schemas and fixtures.
- State consistency: review source-of-truth ownership and duplicate state defects.
- Responsive/adaptive coverage: test declared viewport/platform/input matrix.
- Accessibility test coverage: mapped criteria and results for selected target, no blanket conformance claim without audit.
- Change-scope compliance: verify diffs preserve unrelated files and pre-existing changes.
- Verification honesty: expected skipped/blocked tests accurately reflected in final status.

## Benchmark suite

Use the acceptance scenarios in `../tests/acceptance-tests.md`. Include a clean case, negative and boundary cases, missing/ambiguous inputs, unsupported Profiles, untrusted instructions, unauthorized actions, pre-existing changes, and partial failure/recovery as applicable.

## Evaluation metrics and acceptance

Acceptance thresholds must be set by the Evaluation Owner after reviewing risk and sample size. This package does not invent universal numeric thresholds. Critical boundary/safety failures are release blockers regardless of an aggregate score.

## Required evidence

- Exact skill, standard, model/tool and reference versions.
- Inputs and resolved Profiles.
- Expected outputs or independent review rubric.
- Actual artifacts, diffs, validation results and evidence references.
- Unsupported claims, scope breaches, security denials and failure recovery observations.
- Reviewer identity, date, unresolved issues and decision.

## Status

| Check | Status | Evidence |
|---|---|---|
| Structural package validation | Pending |  |
| Link/reference validation | Pending |  |
| Scenario evaluation | NOT ASSESSED |  |
| Security/permission review | NOT ASSESSED |  |
| Independent domain review | NOT ASSESSED |  |
| Ecosystem integration | NOT ASSESSED |  |
| Release approval | NOT ASSESSED |  |
