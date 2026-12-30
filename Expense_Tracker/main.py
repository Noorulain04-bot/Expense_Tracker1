
"""Personal Expense Tracker - Python CLI Application."""

import math

from tracker import Expense, ExpenseTracker
from storage import load_expenses, append_expense, export_report


def display_expense_table(expenses):
    """Display expenses in aligned columns."""

    if not expenses:
        print("No expenses available.")
        return

    print()
    print(
        f"{'Date':<12} {'Category':<14} "
        f"{'Description':<30} {'Amount':>14}"
    )
    print("-" * 74)

    for expense in expenses:
        print(
            f"{expense.date:<12} "
            f"{expense.category:<14} "
            f"{expense.description:<30.30} "
            f"{expense.amount:>14,.2f}"
        )

    print("-" * 74)


def display_menu():
    """Display the main menu."""

    print("\n" + "=" * 42)
    print("       PERSONAL EXPENSE TRACKER")
    print("=" * 42)
    print("1. Show All Expenses")
    print("2. Totals by Category")
    print("3. Biggest Expense")
    print("4. Quit")
    print("5. Monthly Totals")
    print("6. Add New Expense")
    print("7. Search Expense")
    print("8. Export JSON Report")
    print("-" * 42)


def add_new_expense(tracker):
    """Get expense details and save a new expense."""

    print("\n--- ADD NEW EXPENSE ---")

    date = input("Enter date (YYYY-MM-DD): ").strip()
    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()

    if not date or not category or not description:
        print("Date, category and description cannot be empty.")
        return

    try:
        amount = float(input("Enter amount: ").strip())

        if not math.isfinite(amount) or amount <= 0:
            print("Amount must be a valid positive number.")
            return

    except ValueError:
        print("Invalid amount! Please enter a numeric value.")
        return

    expense = Expense(date, category, description, amount)

    try:
        append_expense(expense)
        tracker.add_expense(expense)

        print("\nExpense added successfully!")
        print(expense)

    except OSError as error:
        print(f"Error saving expense: {error}")


def search_expenses(tracker):
    """Search expenses using a description keyword."""

    print("\n--- SEARCH EXPENSES ---")

    keyword = input("Enter keyword: ").strip()

    if not keyword:
        print("Please enter a search keyword.")
        return

    results = tracker.search_expenses(keyword)

    if results:
        print(f"\nFound {len(results)} matching expense(s).")
        display_expense_table(results)
    else:
        print("No matching expenses found.")


def show_category_summary(tracker):
    """Display category-wise spending."""

    print("\n--- TOTALS BY CATEGORY ---")

    category_totals = tracker.category_summary()

    if not category_totals:
        print("No expense records available.")
        return

    print(f"{'Category':<24} {'Total Spent':>16}")
    print("-" * 42)

    for category, amount in sorted(category_totals.items()):
        print(f"{category:<24} {amount:>16,.2f}")

    print("-" * 42)
    print(f"{'Overall Total':<24} {tracker.total_expenses():>16,.2f}")


def show_monthly_summary(tracker):
    """Display monthly spending totals."""

    print("\n--- MONTHLY TOTALS ---")

    monthly_totals = tracker.monthly_summary()

    if not monthly_totals:
        print("No expense records available.")
        return

    print(f"{'Month':<16} {'Total Spent':>16}")
    print("-" * 34)

    for month, amount in sorted(monthly_totals.items()):
        print(f"{month:<16} {amount:>16,.2f}")

    print("-" * 34)
    print(f"{'Overall Total':<16} {tracker.total_expenses():>16,.2f}")


def main():
    """Run the interactive expense tracker application."""

    tracker = ExpenseTracker()

    try:
        tracker.expenses, tracker.skipped_rows = load_expenses()

    except (OSError, ValueError) as error:
        print(f"Error loading expenses: {error}")
        return

    print("\nWelcome to Personal Expense Tracker!")
    print(f"Successfully loaded: {len(tracker.expenses)} expenses")
    print(f"Skipped invalid rows: {tracker.skipped_rows}")

    while True:

        display_menu()

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            print("\n--- ALL EXPENSES ---")
            display_expense_table(tracker.expenses)

            print(
                f"\nOverall Total: "
                f"Rs. {tracker.total_expenses():,.2f}"
            )

        elif choice == "2":
            show_category_summary(tracker)

        elif choice == "3":
            print("\n--- BIGGEST EXPENSE ---")

            biggest = tracker.biggest_expense()

            if biggest is None:
                print("No expense records available.")
            else:
                display_expense_table([biggest])

        elif choice == "4":
            print("\nThank you for using Personal Expense Tracker!")
            print("Goodbye!")
            break

        elif choice == "5":
            show_monthly_summary(tracker)

        elif choice == "6":
            add_new_expense(tracker)

        elif choice == "7":
            search_expenses(tracker)

        elif choice == "8":
            print("\n--- EXPORT JSON REPORT ---")

            try:
                export_report(tracker.category_summary())

            except OSError as error:
                print(f"Error exporting report: {error}")

        else:
            print("Invalid choice! Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
