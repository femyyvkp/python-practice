# ==================================
# DAY 6 - PYTHON FUNCTIONS
# PROJECT: MENU-DRIVEN CALCULATOR
# ==================================

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b


def modulus(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a % b


def power(a, b):
    return a ** b


def display_menu():
    print("\n===== PYTHON CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Exit")


def calculator():
    while True:

        display_menu()

        choice = input("Choose an option (1-7): ")

        if choice == "7":
            print("Thank you for using calculator!")
            break

        if choice not in ["1", "2", "3", "4", "5", "6"]:
            print("Invalid choice. Try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

        except ValueError:
            print("Please enter valid numbers.")
            continue

        if choice == "1":
            result = add(num1, num2)

        elif choice == "2":
            result = subtract(num1, num2)

        elif choice == "3":
            result = multiply(num1, num2)

        elif choice == "4":
            result = divide(num1, num2)

        elif choice == "5":
            result = modulus(num1, num2)

        elif choice == "6":
            result = power(num1, num2)

        print("Result:", result)


calculator()