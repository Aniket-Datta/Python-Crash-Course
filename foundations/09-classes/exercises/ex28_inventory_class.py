# Store items and quantities inside the object using a dict
class Inventory:
    def __init__(self):
        self.items = {}

    def add(self, name, qty):
        self.items[name] = self.items.get(name, 0) + qty

    def remove(self, name):
        if name in self.items:
            del self.items[name]

    def show(self):
        print("Inventory:")
        for name, qty in self.items.items():
            print(f"- {name}: {qty}")


store = Inventory()
store.add("apples", 10)
store.add("bananas", 5)
store.add("apples", 3)
store.remove("bananas")
store.show()
