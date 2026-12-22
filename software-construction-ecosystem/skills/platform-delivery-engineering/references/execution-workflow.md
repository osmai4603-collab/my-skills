# Execution Workflow — Platform Delivery Engineering

## Modes

- **Greenfield:** create scoped artifacts from approved requirements and architecture.
- **Brownfield Evolution:** discover and preserve current state; identify existing user changes before any write.
- **Targeted Change:** execute only an authorized Work Package and its explicit change scope.

## سير العمل

1. Discover repositories, build scripts, workflows, registries, environments and baseline.
2. Confirm deployment model, artifacts, toolchains, platforms and authorization.
3. Resolve Profiles, runner trust zones, approval checkpoints and network restrictions.
4. Define immutable artifact identity, build input pinning, provenance and retention scope.
5. Design pipeline stages and trust transitions: source, build, tests, security checks, package, attest, publish and promote.
6. Implement scoped CI/CD configuration and reusable units; do not embed secrets.
7. Create container/IaC/deployment assets with pinned inputs and least privilege.
8. Add artifact metadata, provenance/signing hooks and policy checks where supported.
9. Validate syntax, build, artifact identity, promotion and policy gates in isolated CI/staging.
10. Define rollout/recovery criteria and stateful migration constraints; do not assume rollback is safe.
11. Record ImplementationArtifact, ChangeSet, test/provenance evidence and approvals.
12. Stop before production deployment, destruction, publication or secret rotation absent specific approval.

## Mandatory control points

- No workspace mutation before baseline, scope, permissions, plan and recovery are recorded.
- No external side effect without action-specific authorization.
- No destructive or irreversible change unless the user/authorized owner has approved the exact action, target and recovery limitations.
- Reassess downstream artifacts when an upstream contract, decision, requirement or Profile changes.
- Stop on conflicting sources, missing ownership, unknown state or out-of-scope request.
