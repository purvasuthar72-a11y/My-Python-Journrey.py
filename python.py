import json
from datetime import date
mini expense tracker = "expenses.json"


def load_expenses():
    try:
        with open(mini expense tracker, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_expenses(expenses):
    with open(mini expense tracker, "w") as file:
        json.dump(expenses, file, indent=2)


def add_expense(expenses):
    try:
        amount = float(input("Amount: "))
        if amount <= 0:
            print("Enter an amount greater than zero.")
            return
    except ValueError:
        print("Please enter a number.")
        return

    category = input("Category (food, travel, etc.): ")
    note = input("Short note: ")

    expenses.append({
        "amount": amount,
        "category": category,
        "note": note,
        "date": date.today().isoformat()
    })

    save_expenses(expenses)
    print("Expense saved!")


def show_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return

    for expense in expenses:
        print(
            f'{expense["date"]} | {expense["category"]} | '
            f'${expense["amount"]:.2f} | {expense["note"]}'
        )


def show_total(expenses):
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total expenses: ${total:.2f}")


expenses = load_expenses()

while True:
    print("\n1. Add expense")
    print("2. Show expenses")
    print("3. Show total")
    print("4. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense(expenses)
    elif choice == "2":
        show_expenses(expenses)
    elif choice == "3":
        show_total(expenses)
    elif choice == "4":
        break
    else:
        print("Choose 1, 2, 3, or 4.")
