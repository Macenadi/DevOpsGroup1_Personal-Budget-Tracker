import json
import os
from datetime import datetime

class BudgetTracker:
    def __init__(self, filename='budget_data.json'):
        self.filename = filename
        if not os.path.exists(self.filename):
            # Initialize with an empty list and zero balance
            initial_data = {"total_sum": 0.0, "logs": []}
            with open(self.filename, 'w') as f:
                json.dump(initial_data, f, indent=4)

    def add_entry(self, date, entry_type, category, amount):
        with open(self.filename, 'r') as f:
            data = json.load(f)

        # Process amount: Expenses become negative
        final_amount = float(amount) if entry_type == "Income" else -float(amount)
        
        new_log = {
            "date": date,
            "amount": final_amount,
            "category": category
        }
        
        data["logs"].append(new_log)
        data["total_sum"] = sum(item["amount"] for item in data["logs"])

        with open(self.filename, 'w') as f:
            json.dump(data, f, indent=4)
            
    def get_total_balance(self):
        with open(self.filename, 'r') as f:
            data = json.load(f)
            return data.get("total_sum", 0.0)

    # FIXED: Indented to be inside the class and added datetime logic
    def search_logs(self, start_date=None, end_date=None, category="All"):
        with open(self.filename, 'r') as f:
            data = json.load(f)
        
        results = data["logs"]

        # Filter by Date Range
        if start_date and end_date:
            filtered_results = []
            for log in results:
                # Convert string date from JSON back to a date object for comparison
                log_date = datetime.strptime(log['date'], '%Y-%m-%d').date()
                if start_date <= log_date <= end_date:
                    filtered_results.append(log)
            results = filtered_results

        # Filter by Category
        if category != "All":
            results = [log for log in results if log['category'] == category]

        return results