menu = {
    "1": {"name": "Burger", "price": 120},
    "2": {"name": "Pizza", "price": 250},
    "3": {"name": "Sandwich", "price": 100},
    "4": {"name": "French Fries", "price": 80},
    "5": {"name": "Juice", "price": 60}
}

cart = []


def show_menu():
    print("\n========== RESTAURANT MENU ==========")

    for code, item in menu.items():
        print(code, item["name"], "- Rs.", item["price"])

    print("=====================================")


def add_order():
    show_menu()

    code = input("Enter food code: ")

    if code not in menu:
        print("Invalid food code!")
        return

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            return

        cart.append({
            "name": menu[code]["name"],
            "price": menu[code]["price"],
            "quantity": quantity
        })

        print("Order added successfully!")

    except ValueError:
        print("Please enter a valid quantity!")


def view_order():
    if not cart:
        print("Your order is empty!")
        return

    print("\n========== YOUR ORDER ==========")

    total = 0

    for item in cart:
        amount = item["price"] * item["quantity"]
        total += amount

        print(
            item["name"],
            "x", item["quantity"],
            "= Rs.", amount
        )

    print("--------------------------------")
    print("Total Amount: Rs.", total)


def generate_bill():
    if not cart:
        print("Please order something first!")
        return

    total = sum(
        item["price"] * item["quantity"]
        for item in cart
    )

    discount = 0

    if total >= 500:
        discount = total * 0.10

    final_amount = total - discount

    print("\n========== FINAL BILL ==========")

    for item in cart:
        amount = item["price"] * item["quantity"]

        print(
            item["name"],
            "x", item["quantity"],
            "= Rs.", amount
        )

    print("--------------------------------")
    print("Subtotal: Rs.", total)
    print("Discount: Rs.", discount)
    print("Final Amount: Rs.", final_amount)
    print("================================")

    print("Thank you for visiting!")


def main():
    while True:
        print("\n===== RESTAURANT ORDER SYSTEM =====")
        print("1. Show Menu")
        print("2. Add Order")
        print("3. View Order")
        print("4. Generate Bill")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_menu()

        elif choice == "2":
            add_order()

        elif choice == "3":
            view_order()

        elif choice == "4":
            generate_bill()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")


main()