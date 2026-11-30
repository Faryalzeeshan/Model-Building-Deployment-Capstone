-- Step 2 (Option B) / Step 6 (Option B) — SQLite schema from the brief.
-- The CSV route (Option A) is the default in the scripts; this file is the
-- database option, kept so the schema is documented in both places.
-- Usage: sqlite3 capstone.db < sql/schema.sql

CREATE TABLE IF NOT EXISTS customers (
    CustomerID INTEGER PRIMARY KEY,
    Name TEXT,
    Age INTEGER,
    PurchaseAmount REAL,
    Country TEXT,
    Date TEXT
);

CREATE TABLE IF NOT EXISTS customers_final (
    CustomerID INTEGER PRIMARY KEY,
    Name TEXT,
    Age INTEGER,
    PurchaseAmount REAL,
    Country TEXT,
    Date TEXT,
    age_group TEXT,
    purchase_category TEXT
);
