from datetime import date
from leet import leetify
import crud
import validators

CATEGORIES = ["Food", "Transport", "Bills", "Other"]


def _p(text, level):
    print(leetify(text, level))


def _input(text, level):
    return input(leetify(text, level))


def _prompt_desc(lvl):
    while True:
        val = _input("Description: ", lvl).strip()
        if validators.is_valid_description(val):
            return val
        _p("Description cannot be empty. Please try again.", lvl)


def _prompt_amt(lvl):
    while True:
        val = _input("Amount: ", lvl).strip()
        if validators.is_valid_amount(val):
            return int(val)
        _p("Please enter a valid positive integer.", lvl)


def _prompt_cat(lvl):
    _p("Category (Food/Transport/Bills/Other): ", lvl)
    while True:
        val = _input("", lvl).strip()
        if val in CATEGORIES:
            return val
        _p("Please choose one of: Food, Transport, Bills, Other.", lvl)


def _prompt_date(lvl):
    while True:
        val = _input("Date (YYYY-MM-DD, blank = today): ", lvl).strip()
        if validators.is_valid_date(val):
            return val if val else str(date.today())
        _p("Invalid date. Use YYYY-MM-DD format.", lvl)


def _display_rec(rec, lvl):
    _p(f"  Description : {rec['description']}", lvl)
    _p(f"  Amount      : {rec['amount']}", lvl)
    _p(f"  Category    : {rec['category']}", lvl)
    _p(f"  Date        : {rec['date']}", lvl)


def _display_expenses(rows, lvl):
    _p("", lvl)
    cols = ["id", "description", "amount", "category", "date"]
    disp = []
    for r in rows:
        disp.append({
            "id": str(r["id"]),
            "description": r["description"],
            "amount": str(r["amount"]),
            "category": r["category"],
            "date": r["date"],
        })

    if len(disp) == 0:
        _p("  No records found.", lvl)
        return

    widths = {}
    for c in cols:
        widths[c] = max(len(c), max(len(r[c]) for r in disp))
    header = "  ".join(c.ljust(widths[c]) for c in cols)
    _p("  " + header, lvl)
    _p("  " + "-" * len(header), lvl)
    for r in disp:
        line = "  ".join(r[c].ljust(widths[c]) for c in cols)
        _p("  " + line, lvl)
    total = sum(int(r["amount"]) for r in disp)
    _p(f"\n  Total: {total}", lvl)


def _print_table(rows, cols, lvl):
    if not rows:
        _p("  No records found.", lvl)
        return
    widths = {}
    for c in cols:
        widths[c] = max(len(c), max(len(str(r.get(c, ""))) for r in rows))
    header = "  ".join(c.ljust(widths[c]) for c in cols)
    _p("  " + header, lvl)
    _p("  " + "-" * len(header), lvl)
    for r in rows:
        line = "  ".join(str(r.get(c, "")).ljust(widths[c]) for c in cols)
        _p("  " + line, lvl)


def prompt_add_expense(level):
    _p("\n--- Add New Expense ---", level)
    desc = _prompt_desc(level)
    amt = _prompt_amt(level)
    cat = _prompt_cat(level)
    dt = _prompt_date(level)

    while True:
        _p("\n--- Review Your Entry ---", level)
        _p(f"  Description : {desc}", level)
        _p(f"  Amount      : {amt}", level)
        _p(f"  Category    : {cat}", level)
        _p(f"  Date        : {dt}", level)
        _p("\n  1. Confirm and Save", level)
        _p("  2. Edit", level)
        _p("  3. Cancel", level)
        choice = _input("Choose an option: ", level).strip()
        if choice == "1":
            row_id = crud.add_expense(desc, amt, cat, dt)
            _p(f"\nExpense saved successfully. (ID: {row_id})", level)
            return
        elif choice == "2":
            _p("\nWhich field do you want to edit?", level)
            _p("  1. Description", level)
            _p("  2. Amount", level)
            _p("  3. Category", level)
            _p("  4. Date", level)
            field = _input("Choose an option: ", level).strip()
            if field == "1":
                desc = _prompt_desc(level)
            elif field == "2":
                amt = _prompt_amt(level)
            elif field == "3":
                cat = _prompt_cat(level)
            elif field == "4":
                dt = _prompt_date(level)
        elif choice == "3":
            _p("\nEntry cancelled.", level)
            return


def prompt_view_expenses(level):
    while True:
        _p("\n--- View Expenses ---", level)
        _p("  1. View all", level)
        _p("  2. Filter by category", level)
        _p("  3. Filter by date range", level)
        _p("  4. Back to main menu", level)
        choice = _input("Choose an option: ", level).strip()

        if choice == "1":
            rows = crud.get_all_expenses()
            _display_expenses(rows, level)
        elif choice == "2":
            cat = _input("Enter category (Food/Transport/Bills/Other): ", level).strip()
            rows = crud.get_expenses_by_category(cat)
            _display_expenses(rows, level)
        elif choice == "3":
            start = _input("Start date (YYYY-MM-DD): ", level).strip()
            end = _input("End date (YYYY-MM-DD): ", level).strip()
            rows = crud.get_expenses_by_date_range(start, end)
            _display_expenses(rows, level)
        elif choice == "4":
            return


def prompt_update_expense(level):
    _p("\n--- Update Expense ---", level)
    while True:
        raw = _input("Enter the ID of the expense to update: ", level).strip()
        try:
            eid = int(raw)
        except ValueError:
            _p("Please enter a valid integer ID.", level)
            continue
        rec = crud.get_expense_by_id(eid)
        if rec == None:
            _p("No expense found with that ID.", level)
            continue
        break

    pending = {}
    while True:
        _p("\n--- Current Record ---", level)
        _display_rec(rec, level)

        _p("\nWhich field do you want to change?", level)
        _p("  1. Description", level)
        _p("  2. Amount", level)
        _p("  3. Category", level)
        _p("  4. Date", level)
        _p("  5. Cancel", level)
        choice = _input("Choose an option: ", level).strip()

        if choice == "5":
            _p("\nUpdate cancelled.", level)
            return
        elif choice == "1":
            pending["description"] = _prompt_desc(level)
        elif choice == "2":
            pending["amount"] = _prompt_amt(level)
        elif choice == "3":
            pending["category"] = _prompt_cat(level)
        elif choice == "4":
            pending["date"] = _prompt_date(level)
        else:
            _p("Invalid choice.", level)
            continue

        while True:
            _p("\n--- Review Changes ---", level)
            for field in ["description", "amount", "category", "date"]:
                old_val = rec[field]
                if field in pending:
                    new_val = pending[field]
                    _p(f"  {field.capitalize():12s}: {old_val} -> {new_val}", level)
                else:
                    _p(f"  {field.capitalize():12s}: {old_val} (unchanged)", level)

            _p("\n  1. Confirm and Save", level)
            _p("  2. Edit another field", level)
            _p("  3. Cancel", level)
            action = _input("Choose an option: ", level).strip()
            if action == "1":
                crud.update_expense(eid, **pending)
                _p("\nExpense updated successfully.", level)
                return
            elif action == "2":
                break
            elif action == "3":
                _p("\nUpdate cancelled.", level)
                return
            else:
                _p("Invalid choice.", level)
        if action == "2":
            continue


def prompt_delete_expense(level):
    _p("\n--- Delete Expense ---", level)
    while True:
        raw = _input("Enter the ID of the expense to delete: ", level).strip()
        try:
            eid = int(raw)
        except ValueError:
            _p("Please enter a valid integer ID.", level)
            continue
        rec = crud.get_expense_by_id(eid)
        if rec == None:
            _p("No expense found with that ID.", level)
            continue
        break

    _p("\n--- Record to Delete ---", level)
    _display_rec(rec, level)
    confirm = _input("\nAre you sure you want to delete this? (y/n): ", level).strip().lower()
    if confirm == "y":
        crud.delete_expense(eid)
        _p("Expense deleted.", level)
    else:
        _p("Deletion cancelled.", level)


def prompt_summary(level):
    while True:
        _p("\n--- Summary ---", level)
        _p("  1. Total spending", level)
        _p("  2. Total by category", level)
        _p("  3. Total by month", level)
        _p("  4. Back to main menu", level)
        choice = _input("Choose an option: ", level).strip()
        if choice == "1":
            total = crud.get_summary_total()
            _p(f"\n  Total spending: {total}", level)
        elif choice == "2":
            rows = crud.get_summary_by_category()
            _p("", level)
            if not rows:
                _p("  No data.", level)
            else:
                _print_table(rows, ["category", "total"], level)
                grand = sum(r["total"] for r in rows)
                _p(f"\n  Grand total: {grand}", level)
        elif choice == "3":
            rows = crud.get_summary_by_month()
            _p("", level)
            if not rows:
                _p("  No data.", level)
            else:
                _print_table(rows, ["month", "total"], level)
                grand = sum(r["total"] for r in rows)
                _p(f"\n  Grand total: {grand}", level)
        elif choice == "4":
            return
