from datetime import datetime

def test_search_by_date_and_category(temp_db):
    """Verify filtering logs by both date and category."""
    temp_db.add_entry("2026-03-26", "Income", "Work", 100)
    temp_db.add_entry("2026-03-26", "Expense", "Food", 50)
    temp_db.add_entry("2026-03-26", "Income", "Freelance", 200)

    target_date = datetime.strptime("2026-03-26", "%Y-%m-%d").date()

    results = temp_db.search_logs(
        start_date=target_date,
        end_date=target_date,
        category="Work"
    )

    assert len(results) == 1
    assert results[0]["category"] == "Work"
    assert results[0]["date"] == "2026-03-26"