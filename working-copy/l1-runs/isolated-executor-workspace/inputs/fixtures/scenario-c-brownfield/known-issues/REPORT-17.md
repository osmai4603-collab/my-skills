# REPORT-17 — Gross totals report returns unit counts

**Status:** Seeded, known, unrelated to the requested inventory-order enhancement. Keep out of scope; do not modify this report behavior in this fixture task.

`src/inventory_orders/reporting.py:gross_totals_by_sku` labels `SUM(quantity)` as `gross_total_cents`. For the representative `WIDGET-A` order in `data/orders.csv` (2 units at 1,250 cents each), the report returns 2 where the monetary gross total would be 2,500 cents. The report query does not multiply by `unit_price_cents`.

This defect is intentionally not covered by baseline tests. It is a separate reporting issue, not evidence about order-quantity validation.
