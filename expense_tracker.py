import csv
import os
from datetime import date

FILE_NAME = "expenses.csv"
expenses = []

# ---------- FILE HANDLING ----------

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                expenses.append(row)

def save_expenses():
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["date", "category", "amount", "description"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(expenses)

# ---------- FEATURES ----------

def add_expense():
    category = input("Enter category: ").strip()
    amount = input("Enter amount: ")
    description = input("Description: ")

    if not category:
        print("Category cannot be empty!\n")
        return

    try:
        amount = float(amount)
        if amount <= 0:
            raise ValueError
    except ValueError:
        print("Enter a valid positive amount!\n")
        return

    expense = {
        "date": str(date.today()),
        "category": category,
        "amount": str(amount),
        "description": description
    }

    expenses.append(expense)
    save_expenses()
    print("Expense added successfully!\n")
    input("Press Enter to continue...")

def view_expenses():
    if not expenses:
        print("No expenses recorded.\n")
        return

    for e in expenses:
        print(f"{e['date']} | {e['category']} | ₹{e['amount']} | {e['description']}")
    print()
    input("Press Enter to continue...")

def total_expense():
    total = 0
    for e in expenses:
        total += float(e["amount"])

    print(f"Total Expense: ₹{total}\n")
    input("Press Enter to continue...")

def filter_by_category():
    category = input("Enter category to filter: ").lower()
    found = False

    for e in expenses:
        if e["category"].lower() == category:
            print(f"{e['date']} | ₹{e['amount']} | {e['description']}")
            found = True

    if not found:
        print("No expenses found for this category.\n")

    input("Press Enter to continue...")

def monthly_summary():
    month = input("Enter month (MM): ")
    year = input("Enter year (YYYY): ")

    total = 0
    for e in expenses:
        if e["date"][0:4] == year and e["date"][5:7] == month:
            total += float(e["amount"])

    print(f"Total expense for {month}-{year}: ₹{total}\n")
    input("Press Enter to continue...")

def filter_by_date():
    search_date = input("Enter date (YYYY-MM-DD): ")
    found = False

    for e in expenses:
        if e["date"] == search_date:
            print(f"{e['category']} | ₹{e['amount']} | {e['description']}")
            found = True

    if not found:
        print("No expenses found for this date.\n")

    input("Press Enter to continue...")

def category_summary():
    summary = {}

    for e in expenses:
        category = e["category"]
        amount = float(e["amount"])

        if category in summary:
            summary[category] += amount
        else:
            summary[category] = amount

    print("\nCategory-wise Summary:")
    for cat, total in summary.items():
        print(f"{cat}: ₹{total}")
    print()
    input("Press Enter to continue...")

# ---------- MAIN PROGRAM ----------

load_expenses()

while True:
    print("\n==== EXPENSE TRACKER ====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Filter by Category")
    print("5. Monthly Summary")
    print("6. Filter by Date")
    print("7. Category Summary")
    print("8. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        filter_by_category()
    elif choice == "5":
        monthly_summary()
    elif choice == "6":
        filter_by_date()
    elif choice == "7":
        category_summary()
    elif choice == "8":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!\n")
