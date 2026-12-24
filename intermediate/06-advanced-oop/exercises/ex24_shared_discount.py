# Changing a class attribute once affects every object that shares it
class Shirt:
    discount = 0                # percent off, shared by all shirts

    def __init__(self, color, price):
        self.color = color
        self.price = price

    @property
    def sale_price(self):
        return self.price * (100 - Shirt.discount) / 100


shirts = [Shirt("red", 500), Shirt("blue", 800)]

print("Before the sale:")
for shirt in shirts:
    print(f"{shirt.color}: {shirt.sale_price:.2f}")

Shirt.discount = 20             # one change on the class

print("During the sale:")
for shirt in shirts:
    print(f"{shirt.color}: {shirt.sale_price:.2f}")
