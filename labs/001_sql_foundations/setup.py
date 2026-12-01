from pathlib import Path
import sqlite3

def create_fixture(path):
    with sqlite3.connect(path) as db:
        db.executescript("""
        PRAGMA foreign_keys = ON;
        CREATE TABLE IF NOT EXISTS customer(id INTEGER PRIMARY KEY, name TEXT NOT NULL, country TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS purchase(id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customer(id), quantity INTEGER NOT NULL CHECK(quantity > 0), unit_price REAL NOT NULL CHECK(unit_price >= 0));
        INSERT OR IGNORE INTO customer VALUES (1,'Alex','Canada'),(2,'Sam','USA'),(3,'Taylor','Canada'),(4,'Morgan','France');
        INSERT OR IGNORE INTO purchase VALUES (1,1,2,5.0),(2,1,1,3.0),(3,2,3,4.0),(4,3,1,8.0);
        """)

if __name__ == "__main__":
    path = Path(__file__).with_name("store.sqlite3")
    create_fixture(path)
    print(path)
