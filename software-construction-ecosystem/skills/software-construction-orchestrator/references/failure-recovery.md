# Failure, Retry & Recovery Policy

## Failure classes

- `input_missing`: required artifact/decision/approval absent.
- `contract_invalid`: schema or required contract field invalid.
- `version_conflict`: incompatible or stale artifact/contract version.
- `handoff_rejected`: receiving skill rejects scope/input/ownership.
- `handoff_blocked`: receiver cannot proceed.
- `dependency_cycle`: graph cannot be safely ordered.
- `permission_denied`: requested action exceeds authority.
- `baseline_drift`: workspace changed since baseline.
- `execution_failed`: specialist reports failure.
- `partial_execution`: some steps/artifacts changed before failure.
- `tool_unavailable`: required tool/skill unavailable.
- `uncertain_outcome`: external or non-idempotent action may have occurred but result is unknown.

## Recovery protocol

1. Stop only the affected branch unless the issue compromises shared state or workflow integrity.
2. Preserve successful artifacts and all failure evidence.
3. Re-read current artifact/workspace state; do not rely on cached assumptions.
4. Identify the artifact owner and authorized decision owner.
5. Classify retry safety and idempotency. If uncertain, do not retry.
6. Request correction, approval, reconciliation, or a new plan version as appropriate.
7. Retry only within declared attempt bounds and after readiness revalidation.
8. For partial workspace changes, require executor-owned ChangeSet and recovery result. Orchestrator does not perform rollback itself.
9. Record recovery result and residual uncertainty; a recovery plan alone is not evidence of successful recovery.

## Escalation

Escalate to the user/product owner for scope, business, priority or acceptance decisions; to the specialist owner for artifact semantics; to the architecture owner for boundary/dependency decisions; to security owner for control/risk decisions; and to governance/release approver for release authorization.
