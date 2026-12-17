import sqlite3
from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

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
    conn = get_db()
    expenses = conn.execute(
        "SELECT * FROM expenses ORDER BY date DESC"
    ).fetchall()
    conn.close()
    return render_template("index.html", expenses=expenses)

@app.route("/add-sample")
def add_sample():
    conn = get_db()
    conn.execute(
        "INSERT INTO expenses (amount, category, date, note) VALUES (?, ?, ?, ?)",
        (250.0, "Food", "2026-12-17", "Lunch"),
    )
    conn.commit()
    conn.close()
    return redirect(url_for("home"))

init_db()

if __name__ == "__main__":
    app.run(debug=True)