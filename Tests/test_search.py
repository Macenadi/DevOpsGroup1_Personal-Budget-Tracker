import pytest
import os
import json
from Source.Database import BudgetTracker

@pytest.fixture
def temp_db(tmp_path):
    db_file = tmp_path / "test_budget.json"
    return BudgetTracker(filename=str(db_file))

def test_initialization(temp_db):
    """Check if the JSON file is created correctly on startup."""
    assert os.path.exists(temp_db.filename)
    with open(temp_db.filename, 'r') as f:
        data = json.load(f)
    assert data["total_sum"] == 0.0
    assert data["logs"] == []

def test_add_income(temp_db):
    """Check if adding income increases the balance."""
    temp_db.add_entry("2026-03-26", "Income", "Work", 1000)
    assert temp_db.get_total_balance() == 1000.0

def test_add_expense(temp_db):
    """Check if adding an expense correctly subtracts (negative value)."""
    temp_db.add_entry("2026-03-26", "Expense", "Groceries", 50)
    assert temp_db.get_total_balance() == -50.0

def test_search_by_category(temp_db):
    """Verify the category filter works."""
    temp_db.add_entry("2026-03-26", "Income", "Work", 100)
    temp_db.add_entry("2026-03-26", "Expense", "Leisure", 20)

    results = temp_db.search_logs(category="Work")
    assert len(results) == 1
    assert results[0]["category"] == "Work"

def test_search_by_date(temp_db):
    """Verify filtering logs by a specific date."""
    temp_db.add_entry("2026-03-25", "Income", "Work", 200)
    temp_db.add_entry("2026-03-26", "Expense", "Food", 50)
    temp_db.add_entry("2026-03-26", "Income", "Freelance", 300)

    from datetime import datetime
    target_date = datetime.strptime("2026-03-26", "%Y-%m-%d").date()

    results = temp_db.search_logs(start_date=target_date, end_date=target_date)

    assert len(results) == 2
    for entry in results:
        assert entry["date"] == "2026-03-26"