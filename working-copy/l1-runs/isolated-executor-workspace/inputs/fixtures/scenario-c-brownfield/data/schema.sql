CREATE TABLE inventory (
    sku TEXT PRIMARY KEY,
    on_hand_quantity INTEGER NOT NULL,
    reserved_quantity INTEGER NOT NULL DEFAULT 0,
    unit_price_cents INTEGER NOT NULL
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sku TEXT NOT NULL REFERENCES inventory(sku),
    quantity INTEGER NOT NULL,
    status TEXT NOT NULL,
    unit_price_cents INTEGER NOT NULL
);
