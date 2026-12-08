class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name, price):
        self.items.append({"name": name, "price": price})
        print(f"Added {name} (${price})")

    def total(self):
        return sum(item["price"] for item in self.items)

    def show(self):
        print("Cart:")
        for item in self.items:
            print(f"- {item['name']}: ${item['price']}")
        print("Total: $", self.total(), sep="")


cart = ShoppingCart()
cart.add_item("apple", 2)
cart.add_item("bread", 3)
cart.add_item("milk", 4)
cart.show()
