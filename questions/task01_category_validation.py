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
valid_categories = ["Food", "Transport", "Bills", "Shopping", "Entertainment"]
category = input("Masukkan kategori pengeluaran: ").strip().capitalize()

if category in valid_categories:
    print("Kategori valid.")
else:
    print("Kategori tidak valid! Menggunakan 'Other'.")
    category = "Other"

