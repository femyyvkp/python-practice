import json
import os

FILE_NAME = "expenses.json"


def load_expenses():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not read saved data. Starting fresh.")
            return []
    return []


def save_expenses(expenses):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(expenses, file, indent=4)
        print("Data saved successfully!")
    except OSError:
        print("Error saving data!")


def add_expense(expenses):
    try:
        title = input("Enter expense name: ")
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        category = input("Enter category: ")

        expense = {
            "title": title,
            "amount": amount,
            "category": category
        }

        expenses.append(expense)
        save_expenses(expenses)

        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount!")


def view_expenses(expenses):
    if not expenses:
        print("No expenses found!")
        return

    print("\n----- ALL EXPENSES -----")

    for index, expense in enumerate(expenses, start=1):
        print("\nExpense:", index)
        print("Name:", expense["title"])
        print("Amount: ₹", expense["amount"])
        print("Category:", expense["category"])


def show_total(expenses):
    total = sum(item["amount"] for item in expenses)
    print("\nTotal Expenses: ₹", total)


def search_expense(expenses):
    keyword = input("Enter expense name: ").lower()

    found = False

    for expense in expenses:
        if keyword in expense["title"].lower():
            print(expense)
            found = True

    if not found:
        print("Expense not found!")


def main():
    expenses = load_expenses()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total")
        print("4. Search Expense")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            show_total(expenses)

        elif choice == "4":
            search_expense(expenses)

        elif choice == "5":
            save_expenses(expenses)
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.")


try:
    main()
except KeyboardInterrupt:
    print("\nProgram stopped safely.")
finally:
    print("Expense Tracker closed.")