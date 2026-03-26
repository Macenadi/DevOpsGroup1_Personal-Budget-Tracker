============================================================
           PERSONAL BUDGET TRACKER - DEVOPS GROUP 1
============================================================

PROJECT OVERVIEW
----------------
A Python-based desktop application for managing personal finances.
Allows users to add income/expenses, view balances, and save
data locally to a JSON database.

CORE FEATURES:
- Financial Entry Management (Income/Expenses)
- Real-time Balance Calculations
- Modern Dark-Mode GUI (CustomTkinter)
- Automated Quality Control (CI)
- Automated Executable Delivery (CD)

DEVOPS PIPELINE DETAILS
-----------------------
1. CONTINUOUS INTEGRATION (CI)
   - Config: .github/workflows/ci.yml
   - Tool: pytest
   - Function: Runs unit tests on every push to ensure math logic 
     and database interactions remain bug-free.

2. CONTINUOUS DEPLOYMENT (CD)
   - Config: .github/workflows/cd.yml
   - Tool: PyInstaller
   - Function: Automatically builds a Windows 'Main.exe' whenever 
     a version tag (v*) is pushed to GitHub.
   - Output: Standalone executable available in GitHub Releases.

PROJECT STRUCTURE
-----------------
/ (Root)
├── .github/workflows/  # Automation scripts
├── Source/             # Main.py, Database.py
├── Tests/              # test_database.py
├── env/                # Virtual Environment (Local only)
├── requirements.txt    # Dependency list
└── budget_data.json    # Data storage

HOW TO RUN (DEVELOPER)
----------------------
1. Create venv: python -m venv env
2. Activate: .\env\Scripts\activate
3. Install: pip install -r requirements.txt
4. Run: python Source/Main.py

HOW TO TEST
-----------
Run: $env:PYTHONPATH = "Source"; .\env\Scripts\python.exe -m pytest Tests/test_database.py

HOW TO RELEASE (CD TRIGGER)
---------------------------
1. git tag v1.x
2. git push origin v1.x
============================================================
