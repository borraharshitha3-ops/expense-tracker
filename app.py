import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

CATEGORIES = ["Food", "Travel", "Shopping", "Bills", "Other"]

def get_db():
    conn = sqlite3.connect("expenses.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            note TEXT
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    month = request.args.get("month", "")
    category = request.args.get("category", "")

    query = "SELECT * FROM expenses WHERE 1=1"
    params = []
    if month:
        query += " AND substr(date, 1, 7) = ?"
        params.append(month)
    if category:
        query += " AND category = ?"
        params.append(category)
    query += " ORDER BY date DESC, id DESC"

    conn = get_db()
    expenses = conn.execute(query, params).fetchall()
    conn.close()

    total = sum(e["amount"] for e in expenses)

    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]

    return render_template(
        "index.html",
        expenses=expenses,
        total=total,
        categories=CATEGORIES,
        month=month,
        selected_category=category,
        chart_labels=list(totals.keys()),
        chart_values=list(totals.values()),
    )

@app.route("/add", methods=["POST"])
def add():
    conn = get_db()
    conn.execute(
        "INSERT INTO expenses (amount, category, date, note) VALUES (?, ?, ?, ?)",
        (
            request.form["amount"],
            request.form["category"],
            request.form["date"],
            request.form["note"],
        ),
    )
    conn.commit()
    conn.close()
    return redirect(url_for("home"))

@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete(expense_id):
    conn = get_db()
    conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("home"))

init_db()

if __name__ == "__main__":
    app.run(debug=True)