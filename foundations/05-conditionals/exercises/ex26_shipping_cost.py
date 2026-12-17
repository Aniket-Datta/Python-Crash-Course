# Shipping depends on weight, but is free when the order is over 500
orders = [(2, 350), (6, 200), (1, 800)]  # (weight_kg, order_total)

for weight, total in orders:
    if total > 500:
        cost = 0
    elif weight <= 2:
        cost = 50
    elif weight <= 5:
        cost = 100
    else:
        cost = 150
    print(f"Order Rs {total}, {weight} kg -> shipping Rs {cost}")
