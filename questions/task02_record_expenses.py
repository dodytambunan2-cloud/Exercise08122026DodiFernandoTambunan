"""
=========================================
Task 2 - Record Expenses
=========================================

Create a program that asks the user to enter
5 expenses.

Each expense consists of:

- Category
- Amount

Store all expenses inside a list of dictionaries.

Example:

expenses = [
    {
        "category": "Food and Beverage",
        "amount": 50000
    }
]
"""

# Write your solution below

# Task 2: Record Expenses
expenses = [
    {"item": "Nasi Goreng", "category": "Food", "amount": 25000},
    {"item": "KRL Commuter", "category": "Transport", "amount": 8000},
]

item_name = input("Masukkan nama pengeluaran: ").strip()
amount = float(input("Masukkan jumlah biaya: "))

expenses.append({
    "item": item_name,
    "category": category,
    "amount": amount
})