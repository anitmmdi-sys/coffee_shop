from Menu import menu

orders = []


def add_order():
    product = input("Enter product name: ").lower()

    if product in menu:
        quantity = int(input("Enter quantity: "))

        order = {
            "name": product,
            "price": menu[product],
            "quantity": quantity
        }

        orders.append(order)

        print("Order added successfully!")

    else:
        print("This product is not available in the menu.")


def show_orders():
    if len(orders) == 0:
        print("No orders have been registered.")
    else:
        print("\n====== Orders ======")

        for order in orders:
            print("Product:", order["name"])
            print("Price:", order["price"])
            print("Quantity:", order["quantity"])
            print("------------------")