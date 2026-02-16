from flask import Flask, render_template, request, redirect, url_for, flash
import csv
import os
from datetime import datetime

from predict import predict_category


# ================================
# App configuration
# ================================

app = Flask(__name__)
app.secret_key = "ai_expense_tracker_secret_key"

HISTORY_FILE = "expense_history.csv"


# ================================
# Initialize history file
# ================================

def initialize_history_file():

    if not os.path.exists(HISTORY_FILE):

        with open(HISTORY_FILE, "w", newline="", encoding="utf-8") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Expense",
                "Amount",
                "Category",
                "Date",
                "Time"
            ])


# ================================
# Save expense with current time
# ================================

def save_expense(expense, amount, category):

    now = datetime.now()

    date_now = now.strftime("%Y-%m-%d")
    time_now = now.strftime("%H:%M:%S")

    with open(HISTORY_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            expense,
            amount,
            category,
            date_now,
            time_now
        ])


# ================================
# Load history
# ================================

def load_expense_history():

    expenses = []

    if os.path.exists(HISTORY_FILE):

        with open(HISTORY_FILE, "r", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            for row in reader:
                expenses.append(row)

    expenses.reverse()

    return expenses


# ================================
# Summary calculation
# ================================

def calculate_summary(expenses):

    total_expense = 0
    category_count = {}

    for item in expenses:

        try:
            total_expense += float(item["Amount"])
        except:
            pass

        category = item["Category"]

        category_count[category] = category_count.get(category, 0) + 1

    top_category = max(category_count, key=category_count.get) if category_count else "None"

    return {
        "total_expense": total_expense,
        "total_entries": len(expenses),
        "top_category": top_category
    }


# ================================
# Last used time
# ================================

def get_last_used(expenses):

    if not expenses:
        return "No usage yet"

    last = expenses[0]

    return f'{last["Date"]} {last["Time"]}'


# ================================
# Home route
# ================================

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        expense = request.form.get("expense")
        amount = request.form.get("amount")

        if not expense or not amount:

            flash("Please enter valid expense and amount", "danger")
            return redirect(url_for("home"))

        category = predict_category(expense)

        save_expense(expense, amount, category)

        flash(f"Saved! Category: {category}", "success")

        return redirect(url_for("home"))

    expenses = load_expense_history()

    summary = calculate_summary(expenses)

    last_used = get_last_used(expenses)

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return render_template(
        "index.html",
        expenses=expenses,
        summary=summary,
        last_used=last_used,
        current_time=current_time
    )


# ================================
# Run app
# ================================

if __name__ == "__main__":

    initialize_history_file()

    app.run(debug=True)
