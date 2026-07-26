from database import get_connection


def add_expense(description, amount, category, date):
    conn = get_connection()
    cur = conn.execute(
        "INSERT INTO expenses (description, amount, category, date) VALUES (?, ?, ?, ?)",
        (description, amount, category, date),
    )
    conn.commit()
    row_id = cur.lastrowid
    conn.close()
    return row_id


def get_all_expenses():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM expenses").fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_expenses_by_category(category):
    conn = get_connection()
    rows = conn.execute("SELECT * FROM expenses WHERE category = ?", (category,)).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_expenses_by_date_range(start, end):
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM expenses WHERE date >= ? AND date <= ?", (start, end)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_expense_by_id(id):
    conn = get_connection()
    row = conn.execute("SELECT * FROM expenses WHERE id = ?", (id,)).fetchone()
    conn.close()
    return dict(row) if row else None


def update_expense(id, **fields):
    if not fields:
        return False
    conn = get_connection()
    set_clause = ", ".join(f"{k} = ?" for k in fields)
    values = list(fields.values()) + [id]
    cur = conn.execute(f"UPDATE expenses SET {set_clause} WHERE id = ?", values)
    conn.commit()
    conn.close()
    return cur.rowcount > 0


def delete_expense(id):
    conn = get_connection()
    cur = conn.execute("DELETE FROM expenses WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return cur.rowcount > 0


def get_summary_total():
    conn = get_connection()
    row = conn.execute("SELECT COALESCE(SUM(amount), 0) as total FROM expenses").fetchone()
    conn.close()
    return row["total"]


def get_summary_by_category():
    conn = get_connection()
    rows = conn.execute(
        "SELECT category, SUM(amount) as total FROM expenses GROUP BY category"
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_summary_by_month():
    conn = get_connection()
    rows = conn.execute(
        "SELECT SUBSTR(date, 1, 7) as month, SUM(amount) as total "
        "FROM expenses GROUP BY month ORDER BY month"
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]
