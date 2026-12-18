"""Fetch books from a REST API, store them in SQLite, and display them."""
import sqlite3
import sys

import requests

API_URL = "https://openlibrary.org/search.json"


def fetch_books(query="python", limit=20):
    params = {"q": query, "limit": limit, "fields": "key,title,author_name,first_publish_year"}
    response = requests.get(API_URL, params=params, timeout=15)
    response.raise_for_status()
    return [
        (d["key"], d["title"], ", ".join(d.get("author_name", [])) or "Unknown",
         d.get("first_publish_year"))
        for d in response.json().get("docs", [])
        if d.get("key") and d.get("title")
    ]


def save_books(conn, books):
    with conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS books (
            id TEXT PRIMARY KEY, title TEXT NOT NULL, author TEXT, year INTEGER)""")
        conn.executemany("""INSERT INTO books VALUES (?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET title=excluded.title,
            author=excluded.author, year=excluded.year""", books)


def show_books(conn):
    for title, author, year in conn.execute("SELECT title, author, year FROM books ORDER BY year"):
        print(f"{year or 'n/a'} | {title} | {author}")


def main():
    conn = sqlite3.connect("books.db")
    try:
        save_books(conn, fetch_books(*sys.argv[1:2]))
        show_books(conn)
    except (requests.RequestException, ValueError, sqlite3.Error) as exc:
        sys.exit(f"Error: {exc}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
