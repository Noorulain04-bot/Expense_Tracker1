"""Personal Expense Tracker – Python CLI Application."""

import csv
from pathlib import Path


def load_expenses(path):
    """Load expenses from a CSV file and convert amounts to floats."""
    expenses = []
    required_headers = {"date", "category", "description", "amount"}

    try:
        with open(path, mode="r", newline="", encoding="utf-8-sig") as csv_file:
            reader = csv.DictReader(csv_file)
            if reader.fieldnames is None or set(reader.fieldnames) != required_headers:
                raise ValueError(
                    "CSV headers must be: date,category,description,amount"
                )

            for row_number, row in enumerate(reader, start=2):
                try:
                    row["amount"] = float(row["amount"])
                except (TypeError, ValueError) as error:
                    raise ValueError(
                        f"Invalid amount on CSV row {row_number}: {row['amount']!r}"
                    ) from error
                expenses.append(row)

    except FileNotFoundError as error:
        raise FileNotFoundError(f"Expense file not found: {path}") from error
    except OSError as error:
        raise OSError(f"Could not read expense file: {error}") from error

    return expenses


def total_spent(expenses):
    """Return the total amount spent."""
    return sum(expense["amount"] for expense in expenses)


def totals_by_category(expenses):
    """Return spending totals grouped by category."""
    category_totals = {}
    for expense in expenses:
        category = expense["category"]
        category_totals[category] = (
            category_totals.get(category, 0.0) + expense["amount"]
        )
    return category_totals


def biggest_expense(expenses):
    """Return the highest-value expense, or None when there are no expenses."""
    if not expenses:
        return None
    return max(expenses, key=lambda expense: expense["amount"])


def totals_by_month(expenses):
    """Return spending totals grouped by YYYY-MM."""
    monthly_totals = {}
    for expense in expenses:
        month = expense["date"][:7]
        monthly_totals[month] = (
            monthly_totals.get(month, 0.0) + expense["amount"]
        )
    return monthly_totals


def display_expense_table(expenses):
    """Display expense records in aligned columns."""
    print()
    print(f"{'Date':<12} {'Category':<14} {'Description':<30} {'Amount':>14}")
    print("-" * 74)
    for expense in expenses:
        print(
            f"{expense['date']:<12} "
            f"{expense['category']:<14} "
            f"{expense['description']:<30.30} "
            f"{expense['amount']:>14,.2f}"
        )
    print("-" * 74)


def display_menu():
    """Print the main menu."""
    print("\n" + "=" * 38)
    print("       PERSONAL EXPENSE TRACKER")
    print("=" * 38)
    print("1. Show all")
    print("2. Totals by category")
    print("3. Biggest expense")
    print("4. Quit")
    print("5. Monthly totals")
    print("-" * 38)


def main():
    """Run the interactive expense tracker menu."""
    csv_path = Path(__file__).resolve().parent / "data" / "expenses.csv"

    try:
        expenses = load_expenses(csv_path)
    except (OSError, ValueError) as error:
        print(f"Error: {error}")
        return

    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            print("\nALL EXPENSES")
            display_expense_table(expenses)
            print(f"{'Overall total:':<58} {total_spent(expenses):>14,.2f}")

        elif choice == "2":
            print("\nTOTALS BY CATEGORY")
            print(f"{'Category':<24} {'Total spent':>16}")
            print("-" * 42)
            for category, amount in sorted(totals_by_category(expenses).items()):
                print(f"{category:<24} {amount:>16,.2f}")
            print("-" * 42)
            print(f"{'Overall total':<24} {total_spent(expenses):>16,.2f}")

        elif choice == "3":
            expense = biggest_expense(expenses)
            print("\nBIGGEST EXPENSE")
            if expense is None:
                print("No expense records are available.")
            else:
                display_expense_table([expense])

        elif choice == "4":
            print("Thank you for using Personal Expense Tracker. Goodbye!")
            break

        elif choice == "5":
            print("\nMONTHLY TOTALS")
            print(f"{'Month':<16} {'Total spent':>16}")
            print("-" * 34)
            for month, amount in sorted(totals_by_month(expenses).items()):
                print(f"{month:<16} {amount:>16,.2f}")
            print("-" * 34)
            print(f"{'Overall total':<16} {total_spent(expenses):>16,.2f}")

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
