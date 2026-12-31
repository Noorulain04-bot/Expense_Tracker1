
import argparse
import csv
import sqlite3
from datetime import datetime

from db import add_expense, get_all, totals_by_category
from storage import load_expenses


def import_csv(path):
    expenses, skipped = load_expenses(path)

    added = 0
    existing = get_all()

    existing_records = {
        (row[1], row[2], row[3] or "", float(row[4]))
        for row in existing
    }

    for expense in expenses:
        try:
            datetime.strptime(expense.date, "%Y-%m-%d")

            if expense.amount < 0:
                skipped += 1
                continue

            record = (
                expense.date,
                expense.category,
                expense.description or "",
                float(expense.amount)
            )

            if record in existing_records:
                skipped += 1
                continue

            add_expense(
                expense.date,
                expense.category,
                expense.description,
                expense.amount
            )

            existing_records.add(record)
            added += 1

        except (ValueError, TypeError):
            skipped += 1

    print(f"Import complete: {added} added, {skipped} skipped.")


def show_summary(month=None):
    if month:
        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Error: month must use YYYY-MM format.")
            return

    totals = totals_by_category(month)

    if not totals:
        print("No expenses found.")
        return

    print("\nExpense Summary")
    print("--------------------")

    grand_total = 0

    for category, total in totals:
        print(f"{category}: {total:.2f}")
        grand_total += total

    print("--------------------")
    print(f"Total: {grand_total:.2f}")


def add_interactive():
    try:
        date = input("Date (YYYY-MM-DD): ").strip()
        datetime.strptime(date, "%Y-%m-%d")

        category = input("Category: ").strip()
        description = input("Description: ").strip()
        amount = float(input("Amount: "))

        if not category or amount < 0:
            raise ValueError

        add_expense(date, category, description, amount)
        print("Expense added successfully.")

    except ValueError:
        print("Error: enter a valid date, category and amount.")


def delete_expense(expense_id):
    conn = sqlite3.connect("expenses.db")

    try:
        cursor = conn.execute(
            "DELETE FROM expenses WHERE id = ?",
            (expense_id,)
        )
        conn.commit()

        if cursor.rowcount:
            print("Expense deleted.")
        else:
            print("No expense found with that ID.")

    finally:
        conn.close()


def export_csv(path):
    rows = get_all()

    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            "id", "date", "category", "description", "amount"
        ])
        writer.writerows(rows)

    print(f"CSV exported to {path}")


def main():
    parser = argparse.ArgumentParser(
        description="PyAnalytics Expense Tracker"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    import_parser = subparsers.add_parser("import")
    import_parser.add_argument("path")

    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("--month")

    subparsers.add_parser("add")

    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("id", type=int)

    export_parser = subparsers.add_parser("export")
    export_parser.add_argument(
        "--format",
        choices=["csv"],
        default="csv"
    )
    export_parser.add_argument(
        "--output",
        default="expenses_export.csv"
    )

    args = parser.parse_args()

    try:
        if args.command == "import":
            import_csv(args.path)

        elif args.command == "summary":
            show_summary(args.month)

        elif args.command == "add":
            add_interactive()

        elif args.command == "delete":
            delete_expense(args.id)

        elif args.command == "export":
            export_csv(args.output)

    except (FileNotFoundError, ValueError, OSError, csv.Error) as error:
        print(f"Error: {error}")

    except sqlite3.Error as error:
        print(f"Database error: {error}")


if __name__ == "__main__":
    main()
