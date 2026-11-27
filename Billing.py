from Order import orders


def calculate_total():
    total = 0

    for order in orders:
        total += order["price"] * order["quantity"]

    return total


def calculate_discount(total):
    if total > 1000000:
        discount = total * 0.10
    else:
        discount = 0

    return discount


def print_invoice():
    if len(orders) == 0:
        print("No orders registered.")
        return

    print("\n====== Invoice ======")

    for order in orders:
        print(
            order["name"],
            "| Quantity:", order["quantity"],
            "| Price:", order["price"]
        )

    total = calculate_total()
    discount = calculate_discount(total)
    final_price = total - discount

    print("-------------------")
    print("Total:", total, "toman")
    print("Discount:", discount, "toman")
    print("Final price:", final_price, "toman")