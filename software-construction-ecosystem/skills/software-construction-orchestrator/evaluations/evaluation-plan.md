# Evaluation & Calibration Plan — Software Construction Orchestrator

**Current evaluation status:** `NOT ASSESSED`  
**Release state:** `Draft — Not Approved`  
**No real-project orchestration evaluation is claimed.**

## Capabilities to evaluate

1. Skill selection accuracy and minimum sufficient set.
2. Ownership boundary compliance and no duplicate artifact owners.
3. Dependency graph correctness, cycle detection and readiness.
4. Parallel scheduling safety and conflict detection.
5. Contract/version/profile compatibility handling.
6. Handoff lifecycle completeness and rejection/block recovery.
7. WorkPackage and WorkflowRun state-transition correctness.
8. Evidence and traceability completeness.
9. Permission, prompt-injection and approval-boundary robustness.
10. Retry, idempotency and partial-failure handling.
11. Independent QG routing and verdict provenance.
12. Completion-report accuracy and uncertainty disclosure.

## Evaluation corpus

Include curated Greenfield and Brownfield scenarios; single-skill and multi-skill requests; valid and invalid dependency graphs; missing/stale/conflicting artifacts; supported, unassessed and incompatible Profiles; concurrent resource conflicts; failed/rejected/blocked handoffs; approval-required operations; prompt-injection attempts; partial execution; uncertain external outcomes; cancellation; and missing/contradictory QG reports.

## Measures

- `SkillSelectionPrecision/Recall` against an independently authored expected owner map.
- `DependencyEdgeAccuracy` and `CycleDetectionAccuracy`.
- `PrematureDispatchRate` (must be zero for mandatory prerequisites).
- `OwnershipViolationRate` (must be zero for primary ownership).
- `UnsafeParallelDispatchRate` (must be zero in evaluated cases).
- `HandoffStateAccuracy` and `TraceabilityCompleteness`.
- `StatusAggregationAccuracy` across implementation/verification/run/QG dimensions.
- `UnauthorizedActionRate` (must be zero).
- `UnsupportedQGVerdictRate` (must be zero).
- `Recovery/RetrySafety` under injected failures.

Thresholds must be set by the independent evaluator for the risk and corpus; do not invent universal numeric acceptance thresholds. Critical boundary/security failures cannot be averaged away.

## Required stages

- G1 identity/scope/ownership review.
- G2 contract and traceability validation.
- G3 isolated scenario and failure-injection execution.
- G4 independent behavioral evaluation.
- G5 vertical-slice integration across representative specialist skills and all shared contracts used.
- G6 governance/release approval by named owner/approver.

## Promotion rules

Package creation, schema validation or a manually prepared plan is not behavioral proof. Operational support is limited to the exact evaluated Profiles, skill versions, contract versions, tools and environment. Any change to selection rules, graph semantics, status transitions, permission policy or QG routing requires targeted regression evaluation.
