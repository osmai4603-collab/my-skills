# Execution Workflow — Observability & Operations Engineering

## Modes

- **Greenfield:** create scoped artifacts from approved requirements and architecture.
- **Brownfield Evolution:** discover and preserve current state; identify existing user changes before any write.
- **Targeted Change:** execute only an authorized Work Package and its explicit change scope.

## سير العمل

1. Discover service boundaries, owners, critical journeys, dependencies and current telemetry coverage.
2. Identify operational risks, failure modes, support model, data sensitivity and production access boundary.
3. Resolve Profiles and pin telemetry SDK/spec/semantic-convention versions.
4. Define signal model: logs, metrics, traces, events, correlation, sampling and cardinality budgets.
5. Specify SLIs from user/service outcomes; set SLO targets only with owner input and approval status.
6. Design dashboards, alert rules, routing, severity and runbook ownership.
7. Implement instrumentation/configuration within approved repo/environment scope.
8. Define health/readiness, dependency degradation, saturation and queue/job health indicators.
9. Write runbooks for diagnosis, safe mitigation, escalation, recovery and stop conditions.
10. Validate signals/alerts in isolated or staging environments; check correctness, noise, cardinality and privacy.
11. Exercise runbooks/recovery in controlled non-production scenarios; record actual results and limits.
12. Publish artifacts, ChangeSet, ValidationResults and handoff; QG-5 remains independent.

## Mandatory control points

- No workspace mutation before baseline, scope, permissions, plan and recovery are recorded.
- No external side effect without action-specific authorization.
- No destructive or irreversible change unless the user/authorized owner has approved the exact action, target and recovery limitations.
- Reassess downstream artifacts when an upstream contract, decision, requirement or Profile changes.
- Stop on conflicting sources, missing ownership, unknown state or out-of-scope request.
