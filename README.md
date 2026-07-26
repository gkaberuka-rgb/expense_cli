# Expense Tracker CLI

A simple command-line expense tracker built with Python and SQLite. Add, view, update, delete, and summarize your expenses with a menu-driven interface.

## Features

- Add expenses with description, amount, category, and date
- View all expenses or filter by category/date range
- Update existing expenses
- Delete expenses
- View summary totals (overall, by category, by month)
- Optional "Cool dev mode" with leetspeak UI

## Requirements

- Python 3.7+

## Setup

1. Clone or download this project
2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   ```
3. Activate the virtual environment:
   - **Linux/Mac:** `source venv/bin/activate`
   - **Windows:** `venv\Scripts\activate`
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:
```bash
python3 main.py
```

### Main Menu

```
1. Add expense      - Add a new expense entry
2. View expenses    - View all or filter by category/date
3. Update expense   - Edit an existing expense by ID
4. Delete expense   - Remove an expense by ID
5. Summary          - View spending totals
6. Exit             - Exit the application
```

### Adding an Expense

1. Select option 1 from the main menu
2. Enter description, amount (positive integer), category (Food/Transport/Bills/Other), and date (YYYY-MM-DD or blank for today)
3. Review your entry
4. Confirm to save, edit to change a field, or cancel to discard

### Viewing Expenses

1. Select option 2 from the main menu
2. Choose to view all, filter by category, or filter by date range
3. Results are displayed in a table with totals

### Updating an Expense

1. Select option 3 from the main menu
2. Enter the expense ID you want to update
3. Choose which field to change (description, amount, category, or date)
4. Review changes and confirm to save

### Deleting an Expense

1. Select option 4 from the main menu
2. Enter the expense ID to delete
3. Confirm deletion (y/n)

### Summary

1. Select option 5 from the main menu
2. View total spending, totals by category, or totals by month

## Cool Dev Mode

When starting the app, you can choose "Cool dev mode" instead of "Normal mode". This applies a leetspeak filter to all UI text at one of five intensity levels:

1. Beginner
2. Easy
3. Medium
4. Hard
5. Insane

The underlying data and logic remain identical — only the display changes.

## Data Storage

All expenses are stored in `expenses.db` (SQLite database), created automatically in the project directory on first run.

## Project Structure

```
expense_tracker/
├── main.py           # Entry point, menu loop
├── database.py       # Database connection and setup
├── crud.py           # Database operations (add/view/update/delete)
├── prompts.py        # User interaction flows
├── validators.py     # Input validation
├── leet.py           # Leetspeak wrapper
├── banner.py         # ASCII banner display
├── requirements.txt  # Python dependencies
└── expenses.db       # SQLite database (created at runtime)
```
