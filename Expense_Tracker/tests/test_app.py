import db
import app as flask_app
import pytest


@pytest.fixture
def test_database(tmp_path, monkeypatch):

    database_path = tmp_path / "test_expenses.db"

    monkeypatch.setattr(
        db,
        "DB_NAME",
        str(database_path)
    )

    db.init_db()

    flask_app.app.config["TESTING"] = True

    return flask_app.app.test_client()


# Test 1: Bad row cleaning

def test_clean_bad_row():

    bad_row = {
        "date": "invalid-date",
        "category": "Food",
        "description": "Lunch",
        "amount": "abc"
    }

    assert db.clean_expense_row(bad_row) is None


# Test 2: Category totals

def test_category_totals(test_database):

    db.add_expense(
        "2025-03-01", "Food", "Lunch", 500
    )

    db.add_expense(
        "2025-03-02", "Food", "Dinner", 700
    )

    db.add_expense(
        "2025-03-03", "Travel", "Bus", 300
    )

    totals = dict(db.totals_by_category())

    assert totals["Food"] == 1200
    assert totals["Travel"] == 300


# Test 3: Month filter

def test_month_filter(test_database):

    db.add_expense(
        "2025-03-01", "Food", "Lunch", 500
    )

    db.add_expense(
        "2025-04-01", "Travel", "Bus", 300
    )

    response = test_database.get(
        "/expenses?month=2025-03"
    )

    assert response.status_code == 200
    assert b"Lunch" in response.data
    assert b"Bus" not in response.data


# Test 4: Adding expense

def test_add_expense(test_database):

    response = test_database.post(
        "/add",
        data={
            "date": "2025-03-15",
            "category": "Food",
            "description": "Lunch",
            "amount": "500"
        },
        follow_redirects=True
    )

    assert response.status_code == 200

    expenses = db.get_all()

    assert len(expenses) == 1
    assert expenses[0][3] == "Lunch"
    assert expenses[0][4] == 500
