import sqlite3
import os

DB_NAME = os.getenv("EXPENSE_DB", "expenses.db")


def get_connection(db_path=None):
    path = db_path or DB_NAME
    conn = sqlite3.connect(path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            amount REAL NOT NULL
        )
    """)
    return conn


def init_db(db_path=None):
    conn = get_connection(db_path)
    conn.commit()
    conn.close()


def add_expense(date, category, description, amount, db_path=None):
    conn = get_connection(db_path)
    conn.execute("""
        INSERT INTO expenses (date, category, description, amount)
        VALUES (?, ?, ?, ?)
    """, (date, category, description, amount))
    conn.commit()
    conn.close()


def get_all(db_path=None):
    conn = get_connection(db_path)
    rows = conn.execute("""
        SELECT id, date, category, description, amount
        FROM expenses ORDER BY date DESC
    """).fetchall()
    conn.close()
    return rows


def totals_by_category(month=None, db_path=None):
    conn = get_connection(db_path)

    if month:
        rows = conn.execute("""
            SELECT category, SUM(amount)
            FROM expenses
            WHERE date LIKE ?
            GROUP BY category
        """, (month + "%",)).fetchall()
    else:
        rows = conn.execute("""
            SELECT category, SUM(amount)
            FROM expenses
            GROUP BY category
        """).fetchall()

    conn.close()
    return rows


def delete_expense(expense_id, db_path=None):
    conn = get_connection(db_path)
    conn.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )
    conn.commit()
    conn.close()


def clean_expense_row(row):
    """Validate and clean a CSV expense row."""

    try:
        date = row["date"].strip()
        category = row["category"].strip()
        description = row["description"].strip()
        amount = float(row["amount"])

        from datetime import datetime
        datetime.strptime(date, "%Y-%m-%d")

        if not category or not description or amount <= 0:
            return None

        return date, category, description, amount

    except (ValueError, TypeError, KeyError, AttributeError):
        return None
