# Execution Workflow — Security Engineering

## Modes

- **Greenfield:** create scoped artifacts from approved requirements and architecture.
- **Brownfield Evolution:** discover and preserve current state; identify existing user changes before any write.
- **Targeted Change:** execute only an authorized Work Package and its explicit change scope.

## سير العمل

1. Establish authority, system version, data classification and permitted actions; default read-only.
2. Discover assets, entry points, identities, trust boundaries, dependencies and external integrations.
3. Resolve Profiles and verify policies/regulatory sources with their owner; do not infer obligations.
4. Build threat model with assets, actors, boundaries, attack surfaces, assumptions and plausible abuse cases.
5. Prioritize threats and map each security requirement/control to owner and verification evidence.
6. Specify secure behavior for identity, authorization, input/output, secrets, crypto, logging and privacy.
7. For approved security-specific code/configuration, capture baseline and ChangeSet; modify only named scope.
8. Design safe negative tests using synthetic data and isolated environments.
9. Run permitted scanners/tests; record tool versions, scope, limitations and false-positive review.
10. Separate designed controls, implemented controls, verified controls, residual risk and untested areas.
11. Publish DesignArtifact/ImplementationArtifact and evidence handoff to implementation owners and QG-6.
12. Block live testing, production modifications, disclosure or risk acceptance without action-specific authority.

## Mandatory control points

- No workspace mutation before baseline, scope, permissions, plan and recovery are recorded.
- No external side effect without action-specific authorization.
- No destructive or irreversible change unless the user/authorized owner has approved the exact action, target and recovery limitations.
- Reassess downstream artifacts when an upstream contract, decision, requirement or Profile changes.
- Stop on conflicting sources, missing ownership, unknown state or out-of-scope request.
