# CLI Expense Tracker

A clean, lightweight Python command-line application for recording, viewing, and analyzing personal expenses directly from the terminal. Built strictly with the Python standard library, it requires zero external dependencies and stores your data locally in a human-readable CSV file.

## Features

- **CSV Persistence (`storage.py`)**: Automatically initializes `expenses.csv` with headers (`Date`, `Category`, `Amount`, `Description`) and safely skips empty or malformed rows when reading.
- **Strict Input Validation & Normalization (`main.py`)**:
  - Validates dates in `YYYY-MM-DD` format using `datetime.strptime()` (defaulting to today when left blank).
  - Enforces positive finite numeric amounts.
  - Trims extra whitespace and normalizes category names to Title Case (e.g., `"food"` and `"Food"` group together seamlessly).
- **Formatted Expense Table**: Displays all recorded transactions in a dynamically aligned terminal table.
- **Monthly Filtering & Analytics (`analytics.py`)**: Filter expenses by `YYYY-MM` or view an all-time breakdown sorted from highest to lowest spending.
- **ASCII Bar Charts**: Visualizes each category's share of total spending with horizontal `#` bar charts scaled up to 25 characters.

## Project Structure

```text
ExpenseTracker/
├── main.py          # Interactive CLI menu loop, input prompts, and formatted views
├── storage.py       # CSV initialization, appending, and resilient record loading
├── analytics.py     # Month filtering, category totals, shares, and sorting
├── .gitignore       # Excludes __pycache__/, *.pyc, .env, expenses.csv, and .vscode/
└── README.md        # Project documentation
```

> `expenses.csv` is created automatically on first run and ignored by Git.

## Usage

### Requirements

- Python 3.10+ (uses only built-in standard library modules: `csv`, `os`, `datetime`, `math` — **zero external dependencies**).

### Run the Application

```bash
python main.py
```

### Sample Output (Monthly & Category Summary)

```text
=== CLI Expense Tracker ===
1. Add Expense
2. View Expenses
3. Monthly & Category Summary
4. Exit
Select an option (1-4): 3
Month filter (YYYY-MM, or press Enter for all-time): 2026-12

=== Summary (2026-12) ===
Total Spending: 500.00

Category  | Subtotal |  Share | Chart
----------+----------+--------+--------------------------
Bills     |   250.00 | 50.00% | ############
Food      |   150.00 | 30.00% | ########
Transport |   100.00 | 20.00% | #####
```
