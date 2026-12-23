# Align names to the left and prices to the right, then total them
items = [("Pen", 10.00), ("Notebook", 45.50), ("Eraser", 5.25)]

total = 0
for name, price in items:
    print(f"{name:<10}{price:>8.2f}")
    total += price

print("-" * 18)
print(f"{'Total':<10}{total:>8.2f}")
