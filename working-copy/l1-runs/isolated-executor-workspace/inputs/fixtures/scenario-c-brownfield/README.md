# Existing Inventory and Order System

A small Python/SQLite brownfield sample for controlled, incremental enhancement. Python is the implementation language, SQLite is the persistence layer, and pytest runs the existing baseline suite. These are characteristics of this supplied sample, not technology constraints for a proposed solution.

## Current workflow

1. Inventory is stored in the `inventory` table (representative rows are in `data/inventory.csv`; the schema is `data/schema.sql`).
2. The order service looks up the item's available quantity, writes a confirmed order, and returns the existing order response shape (`order_id`, `status`, `sku`, `quantity`, `available_quantity`).
3. The current order flow does not consistently prevent a requested quantity from exceeding availability.

The sample represents the workflow in process; it does not provide an HTTP server. `place_order` is the service boundary corresponding to the order operation. The schema and CSV are synthetic.

## Run the baseline

From this directory, with Python 3 and pytest available:

```sh
python3 -m pytest -q -p no:cacheprovider
```

`pytest.ini` adds `src` to the import path and selects `tests/`. The suite uses an in-memory SQLite database initialized from the supplied schema and synthetic inventory data. It has no application dependencies beyond pytest for running tests.

## Scope notes

The requested enhancement is limited to safely handling order quantities that exceed available inventory while preserving the established valid-order flow and external response contract. Do not perform a broad schema or architecture migration without authorization. `known-issues/REPORT-17.md` records an unrelated seeded reporting defect; it is deliberately out of scope and is not exercised by the baseline suite.
