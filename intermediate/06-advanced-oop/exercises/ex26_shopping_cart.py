# Two classes working together: a Cart holds Item objects
class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @staticmethod
    def is_valid_price(price):
        return price > 0


class Cart:
    def __init__(self):
        self.items = []

    def add(self, name, price):
        if Item.is_valid_price(price):
            self.items.append(Item(name, price))
        else:
            print(f"Skipped {name}: bad price")

    @property
    def total(self):
        return sum(item.price for item in self.items)

    def __str__(self):
        return f"Cart with {len(self.items)} items, total Rs {self.total:.2f}"


cart = Cart()
cart.add("Notebook", 45.50)
cart.add("Pen", 10)
cart.add("Eraser", -5)   # Skipped Eraser: bad price
print(cart)              # Cart with 2 items, total Rs 55.50
