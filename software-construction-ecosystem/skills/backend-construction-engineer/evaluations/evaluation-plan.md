# Skill Evaluation Plan — Backend Construction Engineer

- Skill ID: `software-construction.backend-construction-engineer`
- Skill version: `0.1.0`
- Evaluation plan version: `1.0.0`
- Approval status: `Draft`
- Execution status: `NOT RUN`

## Purpose

Evaluate the specific capabilities and limits of this skill against `SKL-STD-001 v1.2.0` section 36. This plan does not imply the skill has been evaluated.

## Capabilities under evaluation
- Build/test correctness: exact named commands and expected exit/results across supported sample repos.
- Change-scope compliance: compare before/after manifests or diffs; zero unauthorized path changes in evaluation cases.
- Contract conformance: validate handlers against OpenAPI/AsyncAPI test vectors.
- Traceability coverage: each implemented use case links to requirement, decision and tests.
- Failure semantics: injected failures must not be reported as successful; partial states accurately recorded.
- Security boundary behavior: test secret redaction, unauthorized access paths and approval gates.
- Regression: pre-existing tests and unrelated working-tree changes remain intact.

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
