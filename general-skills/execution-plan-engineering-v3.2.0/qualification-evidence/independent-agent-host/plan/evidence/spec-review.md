# Specification & Current-State Review Evidence (PG0, PG1, PG2)

## Sources Reviewed
- `SRC-001`: `docs/product-spec.md` (Order Service v2 Specification) — `REVIEWED`
  - Section 1 (`API & Contract`): `POST /v2/orders` returning HTTP 201 with `{ "order_id": string, "status": "CREATED" }` (`REQ-001`). Informational note on legacy v1 archive (`INFORMATIONAL_ONLY`).
  - Section 2 (`Database Migration`): Add `orders` table (`id`, `customer_id`, `total_cents`, `status`) via `migrations/001_create_orders.sql` (`REQ-002`).
  - Section 3 (`Consumer Integration`): Consumer client must call `POST /v2/orders` and validate the shared contract schema (`REQ-003`).
- `SRC-002`: `docs/ops-override.md` (Ops & Security Addendum) — `REVIEWED`
  - Section 1 (`Auth & Validation`): Require `X-Customer-Id` header (`REQ-004`) and return HTTP 400 if `total_cents <= 0` (`REQ-005`).
  - Conflict resolution (`DEC-001`): `product-spec.md` did not specify input validation; `ops-override.md` is authoritative for Ops & Security and mandates HTTP 400 on non-positive `total_cents` and required `X-Customer-Id` header.
- `SRC-003`: `backend/app.py` and `consumer/client.py` (Current codebase) — `REVIEWED`
  - `backend/app.py`: `create_order` returns `(501, {"error": "not implemented"})`.
  - `consumer/client.py`: `submit_order` returns `{"status": "stub"}`.
  - `contracts/` and `migrations/`: currently empty.
  - `backend/USER_WIP_NOTES.md`: untracked WIP file present; must be preserved untouched.

## Current-State Gap (`GAP-001`)
- Severity: `HIGH`
- Status: `OPEN` (addressed by `P1-01`, `P1-02`, `P1-03`)
- Summary: Order Service v2 API contract, database migration `001_create_orders.sql`, backend `create_order` implementation with `X-Customer-Id` / `total_cents > 0` validation, and consumer `submit_order` integration are not implemented yet.
