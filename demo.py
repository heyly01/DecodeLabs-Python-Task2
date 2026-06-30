import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
from datetime import datetime
from collections import defaultdict
import matplotlib.pyplot as plt

expenses = []

# ---------------------------
# Functions
# ---------------------------

def add_expense():
    try:
        amount = float(amount_entry.get())

        if amount <= 0:
            raise ValueError

        category = category_var.get()
        description = description_entry.get()

        date = datetime.now().strftime("%d-%m-%Y")

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append(expense)

        tree.insert(
            "",
            "end",
            values=(
                date,
                category,
                description,
                f"₹{amount:.2f}"
            )
        )

        update_dashboard()

        amount_entry.delete(0, tk.END)
        description_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Enter a valid amount."
        )


def update_dashboard():
    if not expenses:
        total_var.set("₹0.00")
        avg_var.set("₹0.00")
        highest_var.set("₹0.00")
        transaction_var.set("0")
        return

    total = sum(x["amount"] for x in expenses)
    avg = total / len(expenses)
    highest = max(x["amount"] for x in expenses)

    total_var.set(f"₹{total:.2f}")
    avg_var.set(f"₹{avg:.2f}")
    highest_var.set(f"₹{highest:.2f}")
    transaction_var.set(str(len(expenses)))


def delete_selected():
    selected = tree.selection()

    if not selected:
        return

    index = tree.index(selected[0])

    tree.delete(selected[0])
    expenses.pop(index)

    update_dashboard()


def clear_all():
    confirm = messagebox.askyesno(
        "Confirm",
        "Delete all expenses?"
    )

    if confirm:
        expenses.clear()

        for item in tree.get_children():
            tree.delete(item)

        update_dashboard()


def export_csv():
    if not expenses:
        messagebox.showwarning(
            "No Data",
            "No expenses to export."
        )
        return

    file = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV File", "*.csv")]
    )

    if not file:
        return

    with open(file, "w", newline="") as f:
        writer = csv.writer(f)

        writer.writerow(
            ["Date", "Category", "Description", "Amount"]
        )

        for exp in expenses:
            writer.writerow([
                exp["date"],
                exp["category"],
                exp["description"],
                exp["amount"]
            ])

    messagebox.showinfo(
        "Success",
        "CSV exported successfully."
    )


def show_chart():
    if not expenses:
        messagebox.showwarning(
            "No Data",
            "Add expenses first."
        )
        return

    category_totals = defaultdict(float)

    for exp in expenses:
        category_totals[exp["category"]] += exp["amount"]

    plt.figure(figsize=(6, 6))
    plt.pie(
        category_totals.values(),
        labels=category_totals.keys(),
        autopct="%1.1f%%"
    )
    plt.title("Expense Distribution")
    plt.show()


# ---------------------------
# Window
# ---------------------------

root = tk.Tk()
root.title("ExpenseIQ - Expense Manager")
root.geometry("950x650")
root.resizable(False, False)

# ---------------------------
# Title
# ---------------------------

title = tk.Label(
    root,
    text="💰 ExpenseIQ - Expense Manager",
    font=("Arial", 22, "bold")
)
title.pack(pady=10)

# ---------------------------
# Input Frame
# ---------------------------

input_frame = tk.LabelFrame(
    root,
    text="Add Expense",
    padx=10,
    pady=10
)
input_frame.pack(fill="x", padx=10)

tk.Label(input_frame, text="Amount").grid(row=0, column=0)

amount_entry = tk.Entry(input_frame)
amount_entry.grid(row=0, column=1, padx=5)

tk.Label(input_frame, text="Category").grid(row=0, column=2)

category_var = tk.StringVar()
category_box = ttk.Combobox(
    input_frame,
    textvariable=category_var,
    width=15
)

category_box["values"] = (
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Entertainment",
    "Other"
)

category_box.current(0)
category_box.grid(row=0, column=3, padx=5)

tk.Label(input_frame, text="Description").grid(row=0, column=4)

description_entry = tk.Entry(
    input_frame,
    width=25
)

description_entry.grid(
    row=0,
    column=5,
    padx=5
)

tk.Button(
    input_frame,
    text="Add Expense",
    command=add_expense
).grid(row=0, column=6, padx=10)

# ---------------------------
# Dashboard
# ---------------------------

dashboard = tk.Frame(root)
dashboard.pack(fill="x", pady=15)

total_var = tk.StringVar(value="₹0.00")
avg_var = tk.StringVar(value="₹0.00")
highest_var = tk.StringVar(value="₹0.00")
transaction_var = tk.StringVar(value="0")

cards = [
    ("Total Expense", total_var),
    ("Average", avg_var),
    ("Highest", highest_var),
    ("Transactions", transaction_var)
]

for text, var in cards:
    frame = tk.LabelFrame(
        dashboard,
        text=text,
        padx=20,
        pady=15
    )

    frame.pack(
        side="left",
        padx=10,
        fill="both",
        expand=True
    )

    tk.Label(
        frame,
        textvariable=var,
        font=("Arial", 16, "bold")
    ).pack()

# ---------------------------
# Table
# ---------------------------

columns = (
    "Date",
    "Category",
    "Description",
    "Amount"
)

tree = ttk.Treeview(
    root,
    columns=columns,
    show="headings",
    height=15
)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center")

tree.pack(
    fill="both",
    padx=10,
    pady=10
)

# ---------------------------
# Buttons
# ---------------------------

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Delete Selected",
    command=delete_selected
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="Clear All",
    command=clear_all
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="Export CSV",
    command=export_csv
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="Show Analytics",
    command=show_chart
).pack(side="left", padx=5)

root.mainloop()