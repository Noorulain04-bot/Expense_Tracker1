
from db import add_expense as save_expense
from db import get_all


class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date.strip()
        self.category = category.strip().title()
        self.description = description.strip()
        self.amount = float(amount)

    def __str__(self):
        return (
            f"{self.date} | {self.category} | "
            f"{self.description} | Rs. {self.amount:.2f}"
        )


class ExpenseTracker:
    def __init__(self):
        self.expenses = []
        self.skipped_rows = 0
        self.load_from_database()

    def load_from_database(self):
        self.expenses = []

        for row in get_all():
            expense = Expense(
                row[1],
                row[2],
                row[3] or "",
                row[4]
            )
            self.expenses.append(expense)

    def add_expense(self, expense):
        save_expense(
            expense.date,
            expense.category,
            expense.description,
            expense.amount
        )
        self.expenses.append(expense)

    def show_expenses(self):
        if not self.expenses:
            print("No expenses found.")
            return

        for expense in self.expenses:
            print(expense)

    def total_expenses(self):
        return sum(expense.amount for expense in self.expenses)

    def category_summary(self):
        totals = {}

        for expense in self.expenses:
            category = expense.category
            totals[category] = totals.get(category, 0) + expense.amount

        return totals

    def monthly_summary(self):
        totals = {}

        for expense in self.expenses:
            month = expense.date[:7]
            totals[month] = totals.get(month, 0) + expense.amount

        return totals

    def biggest_expense(self):
        if not self.expenses:
            return None

        return max(
            self.expenses,
            key=lambda expense: expense.amount
        )

    def search_expenses(self, keyword):
        keyword = keyword.strip().lower()

        return [
            expense for expense in self.expenses
            if keyword in expense.description.lower()
        ]
