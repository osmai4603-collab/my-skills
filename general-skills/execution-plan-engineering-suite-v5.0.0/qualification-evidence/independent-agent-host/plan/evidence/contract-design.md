# Work Decomposition, Scheduling, Risk & Baseline Evidence (PG3–PG8)

## Work Breakdown & Ownership (PG3)
- `P1-01` (Contract Architect): Define shared Order Service v2 API & validation contract under `contracts/`. Covers `REQ-001`, `REQ-004`, `REQ-005`.
- `P1-02` (Backend Engineer): Implement `001_create_orders.sql` under `migrations/` and `create_order` in `backend/app.py` with `X-Customer-Id` and `total_cents > 0` (HTTP 400) validation. Covers `REQ-001`, `REQ-002`, `REQ-004`, `REQ-005`.
- `P1-03` (Consumer Integration Engineer): Implement `submit_order` in `consumer/client.py` calling `POST /v2/orders` and validating responses against the shared contract. Covers `REQ-003`.

## Dependency DAG & Parallelism (PG4, PG5)
- `P1-01` has no dependencies (`WAVE-001`, `SINGLE`).
- `P1-02` depends on `P1-01` (`CONTRACT`: shared API & validation schema must be frozen before backend implementation).
- `P1-03` depends on `P1-01` (`CONTRACT`: shared API & validation schema must be frozen before consumer integration).
- `WAVE-002` (`PARALLEL`): `[P1-02, P1-03]` have disjoint `owned_paths` (`backend/app.py`, `migrations/001_create_orders.sql` vs `consumer/client.py`), distinct `owner_role`s within `resource_capacity` limits (`max_concurrent_tasks: 1` per role), and `parallel_assessment` status `REVIEWED` with `integration_owner: "Release Integrator"`.

## Acceptance Traceability & Risk Calibration (PG6, PG7, PG8)
- Every `IN_SCOPE` requirement (`REQ-001`..`REQ-005`) is mapped to at least one work package and specific acceptance criterion (`AC-001`..`AC-005`) with distinct `verification_method`, `expected_evidence`, and structured `testability`.
- `RISK-001` (Contract drift or validation mismatch between backend and consumer) is `ASSESSED` using the calibrated 6-factor matrix: `impact=3, reversibility=2, data_sensitivity=2, scope=3, uncertainty=2, concurrency_external_effects=2` -> weighted score `2.33` (`MEDIUM`), `hard_escalation_triggers: []`.
- All gates `PG0`..`PG8` are `PASS` and backed by `evidence_registry` entries with verified SHA-256 checksums.
