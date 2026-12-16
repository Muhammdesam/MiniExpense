import math

expenses = []


def add_expense(amount):
    if not math.isfinite(amount) or amount <= 0:
        return "Invalid amount"

    expenses.append(amount)
    return "Expense added successfully"


def list_expenses():
    return expenses


def total_expenses():
    return round(sum(expenses), 2)

def count_expenses():
    return len(expenses)


def delete_expense(amount):
    if amount in expenses:
        expenses.remove(amount)
        return "Expense deleted successfully"

    return "Expense not found"


def clear_expenses():
    expenses.clear()
    return "All expenses cleared successfully"