from expense_helpers import add_expense, calculate_total


def run_cli():
    expenses = []

    while True:
        title = input("Enter expense title (or type 'done' to finish): ").strip()
        if title == "":
            print("Title cannot be empty.")
            continue
        if title.isdigit():  
            print("Title cannot be a number.")
            continue
        if title.lower() == "done":
            break

        try:
            amount = float(input("Enter amount: "))
            if amount < 0:
                print("Amount cannot be negative.")
                continue
            add_expense(expenses, title, amount)
            print("Added:", title, "-", amount)
        except ValueError:
            print("Invalid amount. Please enter a number.")

    print("\n--- Expense Summary ---")
    for item in expenses:
        print(f"{item['title']}: {item['amount']}")

    print("Total Expense:", calculate_total(expenses))


run_cli()