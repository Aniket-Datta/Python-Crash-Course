# Pastrami is sold out: remove every pastrami order first, then make the rest
sandwich_orders = ["tuna", "pastrami", "cheese", "pastrami", "veggie", "pastrami"]
finished_sandwiches = []

print("Sorry, no pastrami today.")
while "pastrami" in sandwich_orders:
    sandwich_orders.remove("pastrami")

while sandwich_orders:
    order = sandwich_orders.pop(0)
    print(f"Making your {order} sandwich.")
    finished_sandwiches.append(order)

print("Finished:", finished_sandwiches)
