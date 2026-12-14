def add_expense(expenses, title, amount):
    expense = {
        "title": title,
        "amount": amount,
    }
    expenses.append(expense)
    return expenses


def calculate_total(expenses):
    total = 0
    for item in expenses:
        total += item["amount"]
    return total