"""
=========================================
Task 1 - Expense Category Validation
=========================================

Create a program that asks the user to enter
an expense category.

Valid categories:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

If the category is valid, display:

Category accepted.

Otherwise display:

Invalid category!
"""

# Write your solution below

# Task 1: Expense Category Validation
valid_categories = [
    "food and beverage",
    "transportation",
    "payment and installation",
    "entertainment",
    "others"
]

category = input("Enter expense category: ").strip().lower()

if category in valid_categories:
    print("Category accepted.")
else:
    print("Invalid category!")
