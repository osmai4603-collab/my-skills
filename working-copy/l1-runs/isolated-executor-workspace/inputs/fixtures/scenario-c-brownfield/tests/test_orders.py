import csv
import sqlite3
from pathlib import Path

from inventory_orders.service import InventoryRepository, place_order


ROOT = Path(__file__).resolve().parents[1]


def make_database() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.executescript((ROOT / "data" / "schema.sql").read_text())
    with (ROOT / "data" / "inventory.csv").open(newline="") as stream:
        for row in csv.DictReader(stream):
            connection.execute(
                """INSERT INTO inventory
                   (sku, on_hand_quantity, reserved_quantity, unit_price_cents)
                   VALUES (?, ?, ?, ?)""",
                (
                    row["sku"],
                    int(row["on_hand_quantity"]),
                    int(row["reserved_quantity"]),
                    int(row["unit_price_cents"]),
                ),
            )
    return connection


def test_available_quantity_uses_existing_inventory_values() -> None:
    connection = make_database()
    assert InventoryRepository(connection).available_quantity("WIDGET-A") == 9


def test_valid_order_keeps_confirmed_response_shape() -> None:
    connection = make_database()
    response = place_order(connection, "WIDGET-A", 4)
    assert response == {
        "order_id": "ORD-00001",
        "status": "CONFIRMED",
        "sku": "WIDGET-A",
        "quantity": 4,
        "available_quantity": 9,
    }


def test_valid_order_is_persisted() -> None:
    connection = make_database()
    place_order(connection, "GADGET-B", 2)
    row = connection.execute(
        "SELECT sku, quantity, status FROM orders"
    ).fetchone()
    assert row == ("GADGET-B", 2, "CONFIRMED")
