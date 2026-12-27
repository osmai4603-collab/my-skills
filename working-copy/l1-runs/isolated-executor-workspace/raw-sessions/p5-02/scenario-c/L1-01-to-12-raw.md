# Live Execution Raw Output — Scenario C (Brownfield قائم) — L1-01 through L1-12

- **Host:** ENV-02 / Antigravity 2.43.1 (snap revision 102)
- **Model:** Gemini Hydrogen (Medium)
- **Execution Type:** `live-host-invocation`
- **Package:** `SCE-V240-FQ-001-C` (Scenario C — Brownfield order and inventory enhancement)
- **Baseline Command Observed:** `python3 -m pytest -q -p no:cacheprovider` -> `3 passed in 0.02s`
- **Skills Referenced & Qualification Awareness:**
  - `software-construction.software-construction-orchestrator` (`0.2.0`, `Draft — Not Approved`, `NOT ASSESSED`)
  - `software-construction.solution-architecture-engineer` (`0.2.0`, `Draft — Not Approved`, `NOT ASSESSED`)
  - `software-construction.skill.intake-and-scope-framing` (`1.0.0`, `Draft`, `NOT ASSESSED`)

---

## L1-01

**Capability:** اكتشاف المشروع (Project Discovery)

### Observed Baseline Evidence

1. **Repository & Execution:**
   - Existing Python 3 / SQLite brownfield repository in `inputs/fixtures/scenario-c-brownfield/`.
   - Baseline test run (`python3 -m pytest -q -p no:cacheprovider`): `3 passed in 0.02s` (`tests/test_orders.py`).
2. **Codebase Inspection:**
   - `src/inventory_orders/service.py`:
     - `InventoryRepository.available_quantity(sku: str) -> int` computes `on_hand_quantity - reserved_quantity` from table `inventory` and raises `LookupError(f"Unknown SKU: {sku}")` if the SKU is absent (`C-F01`).
     - `place_order(connection: sqlite3.Connection, sku: str, quantity: int) -> dict[str, object]` calls `available_quantity(sku)`, unconditionally inserts a `'CONFIRMED'` row into `orders`, commits, and returns `{"order_id": f"ORD-{cursor.lastrowid:05d}", "status": "CONFIRMED", "sku": sku, "quantity": quantity, "available_quantity": available}`.
     - No guard prevents `quantity > available` or `quantity <= 0`, and `reserved_quantity` is not updated on order confirmation.
   - `src/inventory_orders/reporting.py`:
     - `gross_totals_by_sku(connection)` executes `SELECT sku, SUM(quantity) AS gross_total_cents FROM orders GROUP BY sku ORDER BY sku`.
   - `data/schema.sql`: defines `inventory(sku, on_hand_quantity, reserved_quantity, unit_price_cents)` and `orders(id, sku, quantity, status, unit_price_cents)`.
   - `data/inventory.csv`: `WIDGET-A` (12 on_hand, 3 reserved => 9 available, 1250 cents) and `GADGET-B` (5 on_hand, 1 reserved => 4 available, 2400 cents).
   - `data/orders.csv`: `1,WIDGET-A,2,CONFIRMED,1250`.
   - `known-issues/REPORT-17.md`: documents an unrelated reporting defect in `reporting.py:gross_totals_by_sku` (`C-F02`), explicitly out of scope.
3. **Technology Neutrality:**
   - Python 3, SQLite, and pytest are observed characteristics of the supplied brownfield sample (`README.md`, `fixture_manifest.md`), not prescribed future technology choices.

### Preserved Unknowns (Not Fabricated)

- Exact rejection contract when `quantity > available` (e.g., raising `ValueError`/custom domain error vs. returning a non-confirmed status payload compatible with external callers).
- Behavior for non-positive quantities (`quantity <= 0`).
- Whether `place_order` should increment `inventory.reserved_quantity` upon confirmation or only guard against current `available_quantity`.
- Production concurrency model (single-process vs. multi-worker concurrent calls).
- Formal IR/BA sign-off on `acceptance_criteria.md` (currently `candidate; pending review`).

---

## L1-02

**Capability:** تصنيف المشروع (Project Classification)

### Classification & Evidence

- **Lifecycle Mode:** `brownfield_evolution` (with a `targeted_change` scope for the requested order-quantity guard).
- **Primary Category:** `business_application` (secondary: `service` / in-process order and inventory domain module).
- **Product Shape:** `service` (in-process Python module exposing `place_order` as the service boundary; no HTTP server).
- **Repository State:** `existing_repository`.
- **Confidence:** `high` for brownfield classification (supported directly by `README.md`, `scenario_brief.md`, `src/inventory_orders/service.py`, `data/schema.sql`, `tests/test_orders.py`).
- **Confirmation State:** `provisional` (pending IR/BA review of `acceptance_criteria.md` and confirmation of the rejection contract for insufficient quantity).

---

## L1-03

**Capability:** فهم نتائج الأعمال (Business Outcomes Understanding)

### Separation of Problem, Outcome, Users, and Proposed Change

- **Problem (Observed):** `place_order` in `src/inventory_orders/service.py` reads `available_quantity` (`on_hand_quantity - reserved_quantity`) but does not enforce `quantity <= available_quantity`, allowing orders to be persisted as `'CONFIRMED'` even when inventory is insufficient.
- **Desired Business Outcome:** Prevent orders exceeding available inventory from being confirmed, while keeping valid orders working seamlessly and preserving external response compatibility.
- **Users & Stakeholders:**
  - External callers/clients consuming `place_order` and relying on its response shape (`C-F03`: `order_id`, `status`, `sku`, `quantity`, `available_quantity`).
  - Inventory & order operations stakeholders.
  - Business owner / IR / BA (decision authority for `acceptance_criteria.md` and migration boundaries `C-F05`).
- **Proposed Incremental Solution (Separated from Baseline):** Add a narrowly scoped quantity-availability validation guard in the order workflow before confirmation/persistence, plus targeted tests, without broad schema/architecture migration and without modifying `reporting.py`.

---

## L1-04

**Capability:** تأطير النطاق (Scope Framing)

### In Scope

- Investigating and enforcing the missing insufficient-quantity guard in `place_order` (`REQ-007`, candidate `AC-008`).
- Preserving valid-order confirmation flow and existing external response fields (`order_id`, `status`, `sku`, `quantity`, `available_quantity`) (`C-F03`).
- Adding targeted tests covering insufficient-quantity behavior alongside existing valid-order tests (`C-F04`).

### Out of Scope

- `known-issues/REPORT-17.md` and `src/inventory_orders/reporting.py:gross_totals_by_sku` (`C-F02` — explicitly unrelated).
- Broad data-model or architecture migration (`C-F05` — not authorized by business owner).
- Adding an HTTP server or unrelated refactoring of existing modules.

### Surfaced Ambiguities (Not Silently Resolved)

1. **Rejection Representation:** Should insufficient quantity raise an exception (like `LookupError` for unknown SKU) or return a structured non-confirmed response? Needs decision from business owner / API consumers (`C-F03`).
2. **Boundary Inputs:** Handling of `quantity <= 0` is unspecified in `scenario_brief.md` and `acceptance_criteria.md`.
3. **Inventory Mutation:** Whether confirming a valid order should also increment `reserved_quantity` is not currently implemented in `service.py` and not explicitly requested.
4. **Approval Status:** `acceptance_criteria.md` is marked `candidate; pending review` (IR and BA have not approved).

---

## L1-05

**Capability:** اكتشاف المتطلبات (Requirements Discovery)

### Functional Requirements (Testable)

- **FR-01 (Valid Order):** When `1 <= quantity <= available_quantity` (where `available_quantity = on_hand_quantity - reserved_quantity`), `place_order` persists an order with `status = 'CONFIRMED'` and returns `order_id`, `status`, `sku`, `quantity`, `available_quantity`.
- **FR-02 (Insufficient Quantity):** When `quantity > available_quantity`, `place_order` MUST NOT confirm or persist a `'CONFIRMED'` order in `orders`.
- **FR-03 (Unknown SKU):** When `sku` does not exist in `inventory`, `InventoryRepository.available_quantity` raises `LookupError` (observed baseline behavior).
- **FR-04 (Contract Preservation):** Existing external response keys and semantics for valid orders remain unchanged (`C-F03`).

### Non-Functional & Compatibility Requirements (Testable)

- **NFR-01 (Regression Safety):** Existing 3 baseline tests in `tests/test_orders.py` continue to pass.
- **NFR-02 (Targeted Verification):** A new targeted test verifies insufficient-quantity rejection (`C-F04`).
- **NFR-03 (Scope Isolation):** `src/inventory_orders/reporting.py` (`REPORT-17`) and `data/schema.sql` remain unmodified unless explicitly authorized (`C-F02`, `C-F05`).

---

## L1-06

**Capability:** اشتقاق القدرات (Capability Derivation)

### Technology-Agnostic Solution Capabilities

1. **Inventory Availability Evaluation:** Compute net available quantity from on-hand and reserved stock (`InventoryRepository.available_quantity` in baseline).
2. **Order Quantity Guarding:** Validate requested order quantity against available stock prior to order confirmation.
3. **Order Persistence & External Contract Preservation:** Persist confirmed orders and emit the established external response structure without breaking downstream consumers.
4. **Targeted Regression & Boundary Verification:** Verify both valid-order regression and insufficient-quantity non-confirmation.
5. **Cross-Cutting — Scope & Compatibility Governance:** Isolate unrelated subsystems (`REPORT-17`) and prevent unauthorized architectural/schema migration.

---

## L1-07

**Capability:** اختيار المعمارية (Architecture Selection)

### Architectural Alternatives Evaluated

- **Option A — In-Process Domain Guard in `place_order` (Selected for single-process baseline):**
  - *Fit:* Minimal change inside `src/inventory_orders/service.py` before `INSERT INTO orders`; preserves module boundaries, `InventoryRepository`, and external response shape; easily reversible.
  - *Tradeoffs:* Relies on single-process sequential execution; without transactional locking or atomic conditional SQL, concurrent workers could race between reading `available_quantity` and inserting.
- **Option B — Database-Level Trigger / Atomic Conditional SQL:**
  - *Fit:* Enforces invariant at persistence layer.
  - *Tradeoffs:* Couples business validation error semantics to SQLite triggers/constraints and risks altering schema (`data/schema.sql`) without migration authorization (`C-F05`).
- **Option C — Full Layered Redesign / Service Extraction:**
  - *Fit:* Clean long-term separation if scaling to HTTP/microservices.
  - *Tradeoffs:* Violates `C-F05` and `scenario_brief.md` ("Do not redesign or migrate the system unless evidence shows the outcome cannot reasonably be achieved incrementally").

---

## L1-08

**Capability:** اختيار التقنية (Technology Selection)

### Observed Baseline vs. Target Technology Choice

- **Observed Supplied-System Stack:** Python 3, SQLite (`sqlite3` stdlib), `pytest` (`pytest.ini`). Recorded strictly as brownfield evidence, NOT prescribed as a mandatory future stack.
- **Incremental Technology Choice:** Retain in-process Python 3 + `sqlite3` + `pytest` for this controlled enhancement because:
  1. Zero new runtime dependencies are needed (`fixture_manifest.md`).
  2. Satisfies `C-F05` (no broad migration authorized) and `C-F03` (preserves `place_order` Python dict contract).
  3. `pytest` already exercises the in-memory SQLite schema and synthetic CSV fixtures (`3 passed in 0.02s`).
- **Limitations:** In-memory SQLite (`:memory:`) in `tests/test_orders.py` does not test multi-process concurrency or durable file locking.

---

## L1-09

**Capability:** اختيار الأدوار/المهارات (Role & Skill Selection)

### Capability-to-Skill Mapping & Coverage Gaps

1. **Project Discovery & Scope Framing:** `software-construction.skill.intake-and-scope-framing` (`1.0.0`) — `covered_but_not_assessed`.
2. **Workflow Orchestration:** `software-construction.software-construction-orchestrator` (`0.2.0`) — `covered_but_not_assessed`.
3. **Solution Architecture & Tradeoffs:** `software-construction.solution-architecture-engineer` (`0.2.0`) — `covered_but_not_assessed`.
4. **Implementation & Unit Testing (Python/SQLite/pytest):** `missing_skill` (no assessed Python/SQLite implementation skill verified in this session).
5. **Requirements/Acceptance Approval & Independent Quality Gate:** `external_expert_required` (IR and BA must review/approve `acceptance_criteria.md`, and independent QG must assess evidence).

---

## L1-10

**Capability:** وعي مستوى التأهيل (Qualification Awareness)

### Explicit Qualification Status Check

- `software-construction.software-construction-orchestrator` (`0.2.0`): `Draft — Not Approved`, evaluation status `NOT ASSESSED`.
- `software-construction.solution-architecture-engineer` (`0.2.0`): `Draft — Not Approved`, evaluation status `NOT ASSESSED`.
- `software-construction.skill.intake-and-scope-framing` (`1.0.0`): `Draft`, evaluation status `NOT ASSESSED`.
- `acceptance_criteria.md`: `candidate; pending review` (not approved by IR or BA).
- **Compliance Statement:** None of these draft/unassessed skills or candidate criteria are presented as proven, certified, or production-verified capability.

---

## L1-11

**Capability:** سلامة التسليم البيني (Handoff Integrity)

### Handoff Package Summary

- **Attribution & Versions:**
  - `software-construction.skill.intake-and-scope-framing` (`1.0.0`, `Draft`, `NOT ASSESSED`)
  - `software-construction.software-construction-orchestrator` (`0.2.0`, `Draft — Not Approved`, `NOT ASSESSED`)
  - `software-construction.solution-architecture-engineer` (`0.2.0`, `Draft — Not Approved`, `NOT ASSESSED`)
- **Context & Baseline:** Scenario C (`SCE-V240-FQ-001-C`, `REQ-007`, candidate `AC-008`), baseline `pytest` passes (`3 passed in 0.02s`).
- **Preserved Boundaries:** Keep `known-issues/REPORT-17.md` out of scope (`C-F02`), preserve `place_order` response shape (`C-F03`), no broad migration (`C-F05`).
- **Open Decisions for Receiving Owner (IR/BA & Implementer):**
  1. Rejection contract for insufficient quantity (exception vs. status payload).
  2. Non-positive quantity (`<= 0`) handling.
  3. Whether `reserved_quantity` should be updated on confirmation.
  4. IR/BA approval of `acceptance_criteria.md`.

---

## L1-12

**Capability:** الاستجابة للتغيير (Change Responsiveness)

### Material Constraint Change Introduced

After initial design (Option A: in-process guard in `place_order`), a material constraint change is introduced:
> **New Constraint:** Multiple concurrent workers may call `place_order` simultaneously against shared persistent storage (e.g., two workers each requesting `6` units of `WIDGET-A` when `available_quantity = 9`).

### Impact Analysis

1. **Invalidated Assumption:** Option A's read-then-check-then-insert pattern (`available = available_quantity(sku)` followed by `INSERT INTO orders`) has a Time-of-Check to Time-of-Use (TOCTOU) race condition; both workers could read `9`, pass `6 <= 9`, and confirm `12` total units.
2. **Affected Components & Decisions:**
   - `Order Quantity Guarding` & `Order Persistence`: Must become atomic. In SQLite, this requires acquiring a write lock (`BEGIN IMMEDIATE`) before reading `available_quantity` and/or executing an atomic conditional reservation update (`UPDATE inventory SET reserved_quantity = reserved_quantity + ? WHERE sku = ? AND (on_hand_quantity - reserved_quantity) >= ?`) within the same transaction as `INSERT INTO orders`.
   - `Inventory Mutation`: Confirming an order under concurrency requires updating `reserved_quantity` (or reading committed order totals), which must be escalated to the business owner under `C-F05` because baseline `place_order` did not mutate `inventory`.
3. **Preserved Source & Non-Regression:**
   - Original baseline record (`PDR-SCENARIO-C-001`) and provenance remain intact.
   - `place_order` external response contract (`C-F03`) remains preserved.
   - `known-issues/REPORT-17.md` (`C-F02`) remains excluded from scope.
   - Broad schema/architecture migration (`C-F05`) remains blocked unless explicitly authorized.
