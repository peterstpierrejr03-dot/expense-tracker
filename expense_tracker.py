# Expense Tracker Application
# Author: Peter St. Pierre
# Description: CLI app to track and visualize expenses using SQLite and Matplotlib


import matplotlib.pyplot as plt
import sqlite3

print("Expense Tracker Running...")
# Connect to database (it will create one if it doesn't exist)
conn = sqlite3.connect("expenses.db")

# Create a cursor to interact with the database
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT,
    date TEXT
)
""")

conn.commit()

def add_expense():
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount.\n")
        return

    category = input("Enter category (food, rent, etc.): ")
    date = input("Enter date (YYYY-MM-DD): ")

    cursor.execute(
        "INSERT INTO expenses (amount, category, date) VALUES (?, ?, ?)",
        (amount, category, date)
    )

    conn.commit()
    print("Expense added successfully!\n")


def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    print("\n--- All Expenses ---")
    for row in rows:
        print(f"ID: {row[0]} | Amount: ${row[1]} | Category: {row[2]} | Date: {row[3]}")
    print()

def show_chart():
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    data = cursor.fetchall()

    if not data:
        print("No data to display.\n")
        return

    categories = [row[0] for row in data]
    amounts = [row[1] for row in data]

    plt.bar(categories, amounts)
    plt.title("Expenses by Category")
    plt.xlabel("Category")
    plt.ylabel("Total Amount")

    plt.show()

def main():
    while True:
        print("=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Chart")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_chart()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.\n")


main()

