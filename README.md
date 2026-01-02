A simple and interactive command‑line Budget Planner built in Python.
This tool allows users to track income, expenses, and overall budget balance, while also generating a downloadable budget report.
It was created to practice Python fundamentals, data structures, file handling, and user‑friendly CLI design.

**Features**
- Add multiple income sources
- Add categorized expenses
- View a real‑time budget summary
- Automatic calculation of:
- Total income
- Total expenses
- Remaining balance
- Save a formatted budget report to a text file
- Clean and simple command‑line interface

**Tech Stack**
- Built‑in data structures (lists, dictionaries)
- File handling (open(), write mode)
- Command‑line interface (CLI)

**How to Run**
1. Clone the repository
2. Navigate into the project folder
3. Run the program
4. Follow the on‑screen menu to add income, expenses, view summaries, or save your report.

**Example Output**
===== Budget Planner =====
1. Add Income
2. Add Expense
3. View Summary
4. Save Budget to File
5. Exit
==========================
Choose an option (1-5): 3

===== Budget Summary =====
Total Income:   $3000.00
Total Expenses: $1450.00
Balance:        $1550.00
You are under budget. Great job!

**Project Structure**
/budget-planner
│
├── budget_planner.py     # Main program file
├── budget_report.txt     # Generated report (after saving)
└── README.md             # Project documentation

**Sample Generated Report**
===== Budget Report =====

Income:
- Job: $2500.00
- Freelance: $500.00

Expenses:
- Rent: $1000.00
- Food: $300.00
- Transportation: $150.00

Summary:
Total Income:   $3000.00
Total Expenses: $1450.00
Balance:        $1550.00

**What I learned**
- Structuring a Python project using functions
- Using lists and dictionaries to store structured data
- Implementing file I/O to generate downloadable reports
- Designing a clean and interactive CLI menu
- Basic budgeting logic and user input handling

