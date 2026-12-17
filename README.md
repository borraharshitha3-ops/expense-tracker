# Expense Tracker

A full-stack web app to track personal expenses, built with Flask and SQLite.

## Features
- User registration and login with hashed passwords
- Each user sees only their own expenses
- Add and delete expenses (amount, category, date, note)
- Filter by month and category
- Pie chart of spending by category (Chart.js)
- Total spent updates with the filters

## Tech stack
Python, Flask, SQLite, HTML/CSS, Jinja2, Chart.js

## Run locally
1. `python -m venv venv`
2. `venv\Scripts\activate` (Windows)
3. `pip install -r requirements.txt`
4. `python app.py`
5. Open http://127.0.0.1:5000

## What I learned
- Building routes and forms in Flask
- Using parameterized SQL queries to prevent SQL injection
- Password hashing and session-based authentication
- Deploying a web app

## Live demo
(https://expense-tracker-harshitha.onrender.com)