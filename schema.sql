CREATE TABLE IF NOT EXISTS dishes (
    id        INTEGER PRIMARY KEY,
    name      TEXT NOT NULL,
    category  TEXT NOT NULL,
    price     INTEGER NOT NULL CHECK (price > 0),
    available INTEGER NOT NULL DEFAULT 1,
    composition TEXT NOT NULL DEFAULT '',
    calories  INTEGER NOT NULL DEFAULT 0,
    image     TEXT NOT NULL DEFAULT '',
    weight    INTEGER NOT NULL DEFAULT 0,
    badge     TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS orders (
    id         INTEGER PRIMARY KEY,
    table_no   INTEGER NOT NULL,
    status     TEXT NOT NULL DEFAULT 'Нове',
    total      INTEGER NOT NULL,
    created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))
);
CREATE TABLE IF NOT EXISTS order_items (
    order_id INTEGER NOT NULL REFERENCES orders(id),
    dish_id  INTEGER NOT NULL REFERENCES dishes(id),
    qty      INTEGER NOT NULL,
    price    INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS users (
    login    TEXT PRIMARY KEY,
    password TEXT NOT NULL
);
