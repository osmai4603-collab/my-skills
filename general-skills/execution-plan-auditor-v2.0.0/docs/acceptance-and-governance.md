# Acceptance and Governance — v2.0.0

## Mandatory release gates

1. Package identity, file manifest and version consistency pass.
2. JSON Schema and semantic report validator pass.
3. All automated unit, security-path and false-PASS tests pass.
4. Criteria catalog, profile policy and gate map are independently reviewed for semantic completeness.
5. EPA-S01..EPA-S56 are executed against isolated, pinned v3.2.0 fixtures.
6. Critical false-negative / false-readiness threshold is zero.
7. Precision, recall, verdict agreement and severity agreement meet the evaluation-plan thresholds.
8. High-risk scenarios are run on both VS Code and Antigravity; host portfolio minimums are satisfied.
9. All CRITICAL/HIGH findings and baseline-ready claims are independently reviewed.
10. Change log, report contract and evidence package are complete and release is approved.

## Qualification labels

- `IMPLEMENTED`: package artifacts are present.
- `STATICALLY VERIFIED`: structural, schema, hashes and static consistency checks pass.
- `TOOL QUALIFIED`: package utilities pass their unit tests.
- `BEHAVIORALLY QUALIFIED`: the agent meets scenario and calibration thresholds.
- `QUALIFIED_FOR_SUPPORTED_HOSTS`: behavioral qualification plus editor-host matrix and approvals pass.

Do not collapse these labels into one generic PASS.

## Governance

The owner of the audit skill maintains criteria, profile policy, gate map and report contract. Changes to mandatory criteria, blocking semantics, verdict logic or readiness conditions are major contract changes and require a version increment, regression tests and independent approval.
