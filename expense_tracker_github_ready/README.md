# Expense Tracker with CSV Files

A simple menu-driven Python project that records expenses in a CSV file and displays spending totals by category and month.

## Features

- Add an expense with date, category, amount, and note.
- Save expenses permanently in `expenses.csv`.
- Load saved expenses whenever the program starts.
- Display totals by category, by month, and grand total.
- Import a messy CSV file.
- Skip invalid rows and report how many rows were skipped and why.

## Requirements

- Python 3.8 or newer
- No external Python packages are required.

## How to run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python expense_tracker.py
   ```

4. Choose an option from the menu.

## CSV format

The CSV file must have these column names:

`date,category,amount,note`

Use dates in `YYYY-MM-DD` format and positive numbers for amounts.

## Included files

- `expense_tracker.py` — main Python program.
- `expenses.csv` — saved expense data (starts with headers).
- `messy_expenses_sample.csv` — sample file for testing CSV import.
- `screenshots/` — add screenshots of the program menu and totals here.

## Test the CSV import

1. Run the program.
2. Select option `3`.
3. Press Enter to use `messy_expenses_sample.csv`.
4. The program imports valid rows and explains why invalid rows were skipped.

## Example menu

```text
========== EXPENSE TRACKER ==========
1. Add expense
2. View totals by category and month
3. Import messy sample CSV
4. Exit
```

## Concepts used

Python functions, loops, conditionals, dictionaries, lists, file handling, CSV module, exception handling, and date validation.
