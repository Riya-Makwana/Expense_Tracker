import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
from datetime import date

FILE_NAME = "expenses.csv"

# FILE FUNCTIONS 

def save_expense(expense):
    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Date", "Category", "Amount", "Description"])
        writer.writerow(expense)


def load_expenses():
    data = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                data.append(row)
    return data

# BUTTON FUNCTIONS

def add_expense():
    category = category_entry.get()
    amount = amount_entry.get()
    description = desc_entry.get()

    if not category or not amount:
        messagebox.showerror("Error", "Category and Amount required")
        return

    try:
        amount = float(amount)
        if amount <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Enter valid amount")
        return

    expense = [date.today(), category, amount, description]
    save_expense(expense)
    messagebox.showinfo("Success", "Expense Added")

    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    desc_entry.delete(0, tk.END)


def view_expenses():
    for row in tree.get_children():
        tree.delete(row)

    for exp in load_expenses():
        tree.insert("", tk.END, values=exp)


def monthly_summary():
    month = month_entry.get()
    year = year_entry.get()
    total = 0

    for e in load_expenses():
        if e[0][0:4] == year and e[0][5:7] == month:
            total += float(e[2])

    messagebox.showinfo("Monthly Summary", f"Total Expense: ₹{total}")


def category_summary():
    summary = {}

    for e in load_expenses():
        cat = e[1]
        amt = float(e[2])
        summary[cat] = summary.get(cat, 0) + amt

    result = ""
    for k, v in summary.items():
        result += f"{k}: ₹{v}\n"

    messagebox.showinfo("Category Summary", result)

#  GUI 

root = tk.Tk()
root.title("Expense Tracker")
root.geometry("500x600")

# Title
tk.Label(root, text="Expense Tracker", font=("Arial", 16, "bold")).pack(pady=10)

# Inputs
tk.Label(root, text="Category").pack()
category_entry = tk.Entry(root)
category_entry.pack()

tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Label(root, text="Description").pack()
desc_entry = tk.Entry(root)
desc_entry.pack()

# Buttons
tk.Button(root, text="Add Expense", command=add_expense, bg="green", fg="white").pack(pady=5)
tk.Button(root, text="View Expenses", command=view_expenses).pack()

# Table
columns = ("Date", "Category", "Amount", "Description")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=100)

tree.pack(pady=10)

# Summary Inputs
tk.Label(root, text="Month (MM)").pack()
month_entry = tk.Entry(root)
month_entry.pack()

tk.Label(root, text="Year (YYYY)").pack()
year_entry = tk.Entry(root)
year_entry.pack()

# Summary Buttons
tk.Button(root, text="Monthly Summary", command=monthly_summary).pack(pady=5)
tk.Button(root, text="Category Summary", command=category_summary).pack()

root.mainloop()