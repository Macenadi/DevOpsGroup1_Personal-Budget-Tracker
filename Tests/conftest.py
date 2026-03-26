import pytest
from Source.Database import BudgetTracker

@pytest.fixture
def temp_db(tmp_path):
    db_file = tmp_path / "test_budget.json"
    return BudgetTracker(filename=str(db_file))