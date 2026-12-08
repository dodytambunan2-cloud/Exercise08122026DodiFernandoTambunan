"""
=========================================
Task 7 - Functions
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Refactor your code by creating the following functions.

Required functions:

- show_expenses(expenses)
- calculate_total(expenses)
- highest_expense(expenses)

Call all functions in your program and display their outputs.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below

# Function 1 - Display Expenses
def show_expenses(expenses):
    print(f"{'No':<4}{'Category':<26}{'Amount':>10}")
    print()

    for i, expense in enumerate(expenses, start=1):
        print(f"{i:<4}{expense['category']:<26}{expense['amount']:>10}")


# Function 2 - Calculate Total Expense
def calculate_total(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


# Function 3 - Highest Expense
def highest_expense(expenses):
    highest = expenses[0]

    for expense in expenses:
        if expense["amount"] > highest["amount"]:
            highest = expense

    return highest


# Call all functions
show_expenses(expenses)

print()

total = calculate_total(expenses)
print(f"Total Expense: Rp{total}")

print()

highest = highest_expense(expenses)

print("Highest Expense")
print(f"Category : {highest['category']}")
print(f"Amount   : Rp{highest['amount']}")