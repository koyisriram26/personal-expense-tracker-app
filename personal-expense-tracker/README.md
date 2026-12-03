# Personal Expense Tracker

A command-line expense tracker built with Python and SQLite.

## Features

- Add expenses with date, amount, category, and description
- View all saved expenses
- Search by category or month
- Generate monthly category-wise summaries
- Validate dates, amounts, categories, and descriptions

## Run on Windows

Open PowerShell in this folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python app\main.py
```

SQLite is included with Python. The `expenses.db` file is created automatically
when the application starts.

## Categories

Food, Transport, Shopping, Bills, Health, Entertainment, and Other.
