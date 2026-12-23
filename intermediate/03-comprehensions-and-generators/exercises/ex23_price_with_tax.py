# A dict comprehension can build a new dict from an old one
prices = {"pen": 10, "book": 50, "bag": 200}
with_tax = {item: round(price * 1.1, 2) for item, price in prices.items()}
print(with_tax)   # {'pen': 11.0, 'book': 55.0, 'bag': 220.0}
