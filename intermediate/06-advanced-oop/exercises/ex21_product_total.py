# A property is worked out again each time, so it is never out of date
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    @property
    def total(self):
        return self.price * self.quantity


pens = Product("Pen", 10, 3)
print(pens.total)   # 30

pens.quantity = 5
print(pens.total)   # 50
