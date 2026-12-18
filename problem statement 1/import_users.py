"""Import users (name, email) from a CSV file into SQLite.

Usage: python import_users.py users.csv
"""
import csv
import re
import sqlite3
import sys

EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def import_users(csv_path, db_path="users.db"):
    inserted = skipped = 0
    conn = sqlite3.connect(db_path)
    try:
        with open(csv_path, newline="", encoding="utf-8-sig") as f, conn:
            reader = csv.DictReader(f)
            if not {"name", "email"} <= set(reader.fieldnames or []):
                raise ValueError("CSV needs 'name' and 'email' columns")
            conn.execute("""CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY, name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE COLLATE NOCASE)""")
            for row in reader:
                name = (row["name"] or "").strip()
                email = (row["email"] or "").strip()
                if not name or not EMAIL.match(email):
                    skipped += 1
                    continue
                cur = conn.execute(
                    "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", (name, email))
                inserted += cur.rowcount
                skipped += 1 - cur.rowcount
    finally:
        conn.close()
    return inserted, skipped


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python import_users.py users.csv")
    try:
        added, ignored = import_users(sys.argv[1])
    except (OSError, ValueError, csv.Error, sqlite3.Error) as exc:
        sys.exit(f"Error: {exc}")
    print(f"Inserted {added}, skipped {ignored} (invalid or duplicate)")
