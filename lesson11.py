import json

expenses = [
    {"title": "Coffee", "amount": 150},
    {"title": "Notebook", "amount": 120},
]

# Save expenses to expenses.json
with open("expenses.json", "w", encoding="utf-8") as file:
    json.dump(expenses, file, indent=2)




try:
    with open("expenses.json", "r", encoding="utf-8") as file:
        loaded_expenses = json.load(file)

    total = 0
    for item in loaded_expenses:
        total += item["amount"]

    print("Loaded items:", loaded_expenses)
    print("Total:", total)
except FileNotFoundError:
    print("expenses.json not found yet.")