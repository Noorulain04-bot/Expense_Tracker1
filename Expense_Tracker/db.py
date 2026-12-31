
import sqlite3

DB_NAME = "expenses.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            amount REAL NOT NULL
        )
    """)
    conn.commit()
    return conn


def add_expense(date, category, description, amount):
    conn = get_connection()
    try:
        conn.execute(
            """
            INSERT INTO expenses (date, category, description, amount)
            VALUES (?, ?, ?, ?)
            """,
            (date, category, description, amount)
        )
        conn.commit()
    finally:
        conn.close()


def get_all():
    conn = get_connection()
    try:
        cursor = conn.execute(
            "SELECT id, date, category, description, amount FROM expenses"
        )
        return cursor.fetchall()
    finally:
        conn.close()


def totals_by_category(month=None):
    conn = get_connection()
    try:
        if month:
            cursor = conn.execute(
                """
                SELECT category, SUM(amount)
                FROM expenses
                WHERE date LIKE ?
                GROUP BY category
                """,
                (month + "%",)
            )
        else:
            cursor = conn.execute(
                """
                SELECT category, SUM(amount)
                FROM expenses
                GROUP BY category
                """
            )
        return cursor.fetchall()
    finally:
        conn.close()
