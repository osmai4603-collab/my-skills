# Execution Workflow — System Integration Engineer

## Modes

- **Greenfield:** create scoped artifacts from approved requirements and architecture.
- **Brownfield Evolution:** discover and preserve current state; identify existing user changes before any write.
- **Targeted Change:** execute only an authorized Work Package and its explicit change scope.

## سير العمل

1. Discover systems, versions, owners, endpoints and existing integration behavior; preserve baseline.
2. Verify approved architecture, bounded contexts, API/event/data/security contracts.
3. Resolve Profiles and classify interfaces as synchronous, asynchronous, batch, webhook, file or in-process.
4. Define scope, system-of-record ownership, mappings, correlation IDs and failure boundaries.
5. Model delivery guarantees, ordering, duplication, idempotency, retries, timeout budgets and backpressure.
6. Map trust boundaries and approved identity, authorization, transport and data-sharing controls.
7. Implement adapters, mappers, connectors, consumers/producers and workflow wiring within approved interfaces.
8. Implement bounded failure handling, replay/recovery and context propagation without changing contracts.
9. Create and run integration tests with synthetic/approved data; disclose mocks and external dependencies.
10. Validate duplicates, replay, partial failure and compensation behavior; do not treat mocks as live proof.
11. Record ImplementationArtifact, ChangeSet v1.1.0, ValidationResults and handoff to QE/Platform/Operations.
12. Block external publication, partner side effects and production writes absent specific approval.

## Mandatory control points

- No workspace mutation before baseline, scope, permissions, plan and recovery are recorded.
- No external side effect without action-specific authorization.
- No destructive or irreversible change unless the user/authorized owner has approved the exact action, target and recovery limitations.
- Reassess downstream artifacts when an upstream contract, decision, requirement or Profile changes.
- Stop on conflicting sources, missing ownership, unknown state or out-of-scope request.
