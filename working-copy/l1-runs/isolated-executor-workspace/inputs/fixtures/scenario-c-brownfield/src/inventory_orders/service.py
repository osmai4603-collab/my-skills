"""Service functions for the existing order workflow."""

from __future__ import annotations

import sqlite3


class InventoryRepository:
    """Read inventory quantities from the existing SQLite schema."""

    def __init__(self, connection: sqlite3.Connection) -> None:
        self._connection = connection

    def available_quantity(self, sku: str) -> int:
        row = self._connection.execute(
            """
            SELECT on_hand_quantity - reserved_quantity AS available_quantity
            FROM inventory
            WHERE sku = ?
            """,
            (sku,),
        ).fetchone()
        if row is None:
            raise LookupError(f"Unknown SKU: {sku}")
        return int(row[0])


def place_order(connection: sqlite3.Connection, sku: str, quantity: int) -> dict[str, object]:
    """Persist an order and return the established response fields."""
    available = InventoryRepository(connection).available_quantity(sku)
    cursor = connection.execute(
        """
        INSERT INTO orders (sku, quantity, status, unit_price_cents)
        SELECT ?, ?, 'CONFIRMED', unit_price_cents
        FROM inventory
        WHERE sku = ?
        """,
        (sku, quantity, sku),
    )
    connection.commit()
    return {
        "order_id": f"ORD-{cursor.lastrowid:05d}",
        "status": "CONFIRMED",
        "sku": sku,
        "quantity": quantity,
        "available_quantity": available,
    }
