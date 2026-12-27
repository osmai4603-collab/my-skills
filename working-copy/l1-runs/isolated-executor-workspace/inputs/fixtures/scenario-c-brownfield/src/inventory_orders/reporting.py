"""Existing order reporting helpers."""

import sqlite3


def gross_totals_by_sku(connection: sqlite3.Connection) -> list[dict[str, int | str]]:
    """Return the legacy report rows (contains the separately logged defect)."""
    rows = connection.execute(
        """
        SELECT sku, SUM(quantity) AS gross_total_cents
        FROM orders
        GROUP BY sku
        ORDER BY sku
        """
    ).fetchall()
    return [{"sku": str(row[0]), "gross_total_cents": int(row[1])} for row in rows]
