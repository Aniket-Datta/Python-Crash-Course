# An empty list counts as False in an if; a list with items counts as True
orders = []

if orders:
    for order in orders:
        print(f"Preparing {order}.")
else:
    print("No orders yet.")

orders = ["tea", "samosa"]

if orders:
    for order in orders:
        print(f"Preparing {order}.")
else:
    print("No orders yet.")
