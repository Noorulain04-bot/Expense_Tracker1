
from flask import Flask, render_template, request, redirect, url_for
from db import get_all, add_expense, totals_by_category
from datetime import datetime
import math

app = Flask(__name__)


# Dashboard
@app.route("/")
def dashboard():

    expenses = get_all()
    categories = totals_by_category()

    total_spent = sum(float(row[4]) for row in expenses)

    return render_template(
        "index.html",
        total_spent=total_spent,
        categories=categories,
        expenses=expenses
    )


# All expenses and month filter
@app.route("/expenses")
def expenses_page():

    month = request.args.get("month", "").strip()

    expenses = get_all()

    if month:
        try:
            datetime.strptime(month, "%Y-%m")

            expenses = [
                expense for expense in expenses
                if expense[1].startswith(month)
            ]

        except ValueError:
            month = ""

    return render_template(
        "expenses.html",
        expenses=expenses,
        month=month
    )


# Add new expense
@app.route("/add", methods=["POST"])
def add():

    date = request.form.get("date", "").strip()
    category = request.form.get("category", "").strip()
    description = request.form.get("description", "").strip()
    amount_input = request.form.get("amount", "").strip()

    error = None
    amount = 0

    try:
        datetime.strptime(date, "%Y-%m-%d")

        amount = float(amount_input)

        if not math.isfinite(amount) or amount <= 0:
            raise ValueError

        if not category or not description:
            error = "Please fill in all fields."

    except ValueError:
        error = "Please enter a valid date and positive amount."

    if error is not None:
        return render_template(
            "expenses.html",
            expenses=get_all(),
            error=error,
            month=""
        ), 400

    add_expense(date, category, description, amount)

    return redirect(url_for("expenses_page"))


if __name__ == "__main__":
    app.run(debug=True)
