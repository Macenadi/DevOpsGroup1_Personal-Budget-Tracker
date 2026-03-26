import customtkinter as ctk
import tkinter as tk
from tkcalendar import DateEntry
from Database import BudgetTracker
from datetime import datetime

# Set theme to Light/White
ctk.set_appearance_mode("light") 
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Budget Tracker Pro")
        self.geometry("1000x750")
        self.configure(fg_color="white") # Force main window to white
        self.db = BudgetTracker()

        # Split UI into Two Columns
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Style Constants
        BTN_YELLOW = "#FFCC00" # A solid gold/yellow
        BTN_HOVER = "#FFD700"
        TXT_COLOR = "black"

        # --- LEFT PANEL: INPUT ---
        self.left_panel = ctk.CTkFrame(self, width=300, fg_color="#F2F2F2") # Light grey frame
        self.left_panel.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
        ctk.CTkLabel(self.left_panel, text="ADD ENTRY", font=("Roboto", 16, "bold")).pack(pady=10)
        
        ctk.CTkLabel(self.left_panel, text="Date:").pack()
        self.cal = DateEntry(self.left_panel, date_pattern='y-mm-dd')
        self.cal.pack(pady=5)
        
        ctk.CTkLabel(self.left_panel, text="Category:").pack()
        self.cat_menu = ctk.CTkOptionMenu(self.left_panel, values=["Groceries", "Leisure", "Work", "Transport", "Bills", "Utilities"], 
                                         fg_color=BTN_YELLOW, button_color=BTN_YELLOW, text_color=TXT_COLOR)
        self.cat_menu.pack(pady=5)
        
        ctk.CTkLabel(self.left_panel, text="Type:").pack()
        self.type_menu = ctk.CTkOptionMenu(self.left_panel, values=["Income", "Expense"], 
                                          fg_color=BTN_YELLOW, button_color=BTN_YELLOW, text_color=TXT_COLOR)
        self.type_menu.pack(pady=5)
        
        self.amount_entry = ctk.CTkEntry(self.left_panel, placeholder_text="Amount")
        self.amount_entry.pack(pady=10)
        
        # Save Button
        ctk.CTkButton(self.left_panel, text="Save Log", command=self.save_data, 
                      fg_color=BTN_YELLOW, hover_color=BTN_HOVER, text_color=TXT_COLOR).pack(pady=10)

        # --- RIGHT PANEL: SEARCH & RESULTS ---
        self.right_panel = ctk.CTkFrame(self, fg_color="white")
        self.right_panel.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        ctk.CTkLabel(self.right_panel, text="SEARCH & FILTER", font=("Roboto", 16, "bold")).pack(pady=10)
        
        self.filter_frame = ctk.CTkFrame(self.right_panel, fg_color="#F2F2F2")
        self.filter_frame.pack(fill="x", padx=10, pady=5)

        self.start_cal = DateEntry(self.filter_frame, date_pattern='y-mm-dd')
        self.start_cal.pack(side="left", padx=5)
        
        self.end_cal = DateEntry(self.filter_frame, date_pattern='y-mm-dd')
        self.end_cal.pack(side="left", padx=5)

        self.search_cat = ctk.CTkOptionMenu(self.filter_frame, values=["All", "Groceries", "Leisure", "Work", "Transport", "Bills", "Utilities"],
                                           fg_color=BTN_YELLOW, button_color=BTN_YELLOW, text_color=TXT_COLOR)
        self.search_cat.pack(side="left", padx=5)

        ctk.CTkButton(self.right_panel, text="Manual Search", command=self.perform_search,
                      fg_color=BTN_YELLOW, hover_color=BTN_HOVER, text_color=TXT_COLOR).pack(pady=5)

        # Quick Search Buttons
        self.quick_frame = ctk.CTkFrame(self.right_panel, fg_color="transparent")
        self.quick_frame.pack(fill="x", padx=10, pady=10)

        for mode_text, mode_val in [("This Month", "month"), ("This Year", "year"), ("Show All", "all")]:
            ctk.CTkButton(self.quick_frame, text=mode_text, width=100, 
                          command=lambda m=mode_val: self.quick_filter(m),
                          fg_color=BTN_YELLOW, hover_color=BTN_HOVER, text_color=TXT_COLOR).pack(side="left", padx=5)

        # Results Display
        self.results_box = ctk.CTkTextbox(self.right_panel, width=500, height=300, font=("Courier New", 12),
                                         fg_color="#FFFFFF", border_color="#CCCCCC", border_width=2, text_color="black")
        self.results_box.pack(pady=10, padx=10, fill="both", expand=True)

    def quick_filter(self, mode):
        today = datetime.now()
        if mode == "month":
            start = datetime(today.year, today.month, 1).date()
            self.start_cal.set_date(start)
            self.end_cal.set_date(today.date())
        elif mode == "year":
            start = datetime(today.year, 1, 1).date()
            self.start_cal.set_date(start)
            self.end_cal.set_date(today.date())
        elif mode == "all":
            start = datetime(2000, 1, 1).date()
            self.start_cal.set_date(start)
            self.end_cal.set_date(today.date())
            self.search_cat.set("All")
        self.perform_search()

    def perform_search(self):
        start = self.start_cal.get_date()
        end = self.end_cal.get_date()
        cat = self.search_cat.get()
        results = self.db.search_logs(start, end, cat)
        
        self.results_box.delete("1.0", "end")
        period_sum = 0
        header = f"{'DATE':<12} | {'CATEGORY':<12} | {'AMOUNT':<10}\n"
        self.results_box.insert("end", header + "-"*40 + "\n")
        
        for log in results:
            line = f"{log['date']:<12} | {log['category']:<12} | ${log['amount']:>8.2f}\n"
            self.results_box.insert("end", line)
            period_sum += log['amount']
        
        self.results_box.insert("end", f"\n---\nPeriod Total Balance: ${period_sum:.2f}")

    def save_data(self):
        try:
            date_str = self.cal.get() 
            self.db.add_entry(date_str, self.type_menu.get(), self.cat_menu.get(), self.amount_entry.get())
            self.amount_entry.delete(0, 'end')
            self.perform_search() 
        except Exception as e:
            print(f"Error saving data: {e}")

if __name__ == "__main__":
    app = App()
    app.mainloop()