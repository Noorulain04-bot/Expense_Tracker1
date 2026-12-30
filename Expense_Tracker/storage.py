
import csv
import json
import os

from tracker import Expense


DATA_FILE = os.path.join("data", "expenses.csv")
REPORT_FILE = "report.json"


def load_expenses():
    expenses = []
    skipped_rows = 0

    if not os.path.exists(DATA_FILE):
        print("Expenses CSV file not found.")
        return expenses, skipped_rows

    try:
        with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file, skipinitialspace=True)

            for row in reader:
                try:
                    if not row or not any(
                        value and value.strip()
                        for value in row.values()
                        if value is not None
                    ):
                        skipped_rows += 1
                        continue

                    date = (row.get("date") or "").strip()
                    category = (row.get("category") or "").strip()
                    description = (row.get("description") or "").strip()
                    amount = (row.get("amount") or "").strip()

                    if not date or not category or not amount:
                        skipped_rows += 1
                        continue

                    expense = Expense(
                        date,
                        category,
                        description,
                        float(amount)
                    )

                    expenses.append(expense)

                except (ValueError, TypeError):
                    skipped_rows += 1

    except (OSError, csv.Error) as error:
        print("Error reading CSV:", error)

    return expenses, skipped_rows


def append_expense(expense):
    os.makedirs("data", exist_ok=True)

    file_exists = os.path.exists(DATA_FILE)
    write_header = (
        not file_exists or os.path.getsize(DATA_FILE) == 0
    )

    with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if write_header:
            writer.writerow(["date", "category", "description", "amount"])

        writer.writerow([
            expense.date,
            expense.category,
            expense.description,
            expense.amount
        ])


def export_report(category_totals):
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        json.dump(category_totals, file, indent=4)

    print(f"Report successfully exported to {REPORT_FILE}")
