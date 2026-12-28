# min and max accept a key too, and return the whole item
products = [("Bag", 900), ("Pen", 10), ("Notebook", 45)]

cheapest = min(products, key=lambda product: product[1])
dearest = max(products, key=lambda product: product[1])

print(f"Cheapest: {cheapest[0]} (Rs {cheapest[1]})")         # Pen
print(f"Most expensive: {dearest[0]} (Rs {dearest[1]})")     # Bag
