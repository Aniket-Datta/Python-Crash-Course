# The key function can read a value from each dictionary
products = [
    {"name": "Bag", "price": 900},
    {"name": "Pen", "price": 10},
    {"name": "Notebook", "price": 45},
]

for product in sorted(products, key=lambda p: p["price"]):
    print(f"{product['name']}: Rs {product['price']}")   # Pen comes first
