# Execution Workflow — Quality Engineering

## Modes

- **Greenfield:** create scoped artifacts from approved requirements and architecture.
- **Brownfield Evolution:** discover and preserve current state; identify existing user changes before any write.
- **Targeted Change:** execute only an authorized Work Package and its explicit change scope.

## سير العمل

1. Discover test inventory, CI and baseline without modifying files.
2. Confirm requirements, acceptance criteria, invariants, contracts and risk assumptions; flag ambiguity.
3. Resolve Profiles; record unsupported combinations.
4. Create risk-based test strategy, scope, environments, test data and exit criteria.
5. Design test layers, ownership, harness, isolation, fixtures, parallelism and reporting.
6. Map requirements/contracts/invariants to test cases; identify gaps and duplicates.
7. Create scoped tests and synthetic/approved fixtures; never change application logic merely to force a pass.
8. Coordinate CI test-stage implementation with Platform Delivery.
9. Run selected tests with exact command, revision, toolchain and environment recorded.
10. Investigate flakiness; do not suppress or weaken assertions without documented approval.
11. Publish TestExecutionReport, ValidationResults, failures, skips and limitations.
12. Hand off evidence to QG-3 and relevant owners; never issue gate verdicts.

## Mandatory control points

- No workspace mutation before baseline, scope, permissions, plan and recovery are recorded.
- No external side effect without action-specific authorization.
- No destructive or irreversible change unless the user/authorized owner has approved the exact action, target and recovery limitations.
- Reassess downstream artifacts when an upstream contract, decision, requirement or Profile changes.
- Stop on conflicting sources, missing ownership, unknown state or out-of-scope request.
