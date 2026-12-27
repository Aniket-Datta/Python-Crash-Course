# A property works out the total each time you ask for it
from dataclasses import dataclass


@dataclass
class Product:
    name: str
    price: float
    quantity: int = 1

    @property
    def total(self):
        return self.price * self.quantity


pens = Product("Pen", 10.0, 3)
bag = Product("Bag", 899.5)

print(f"{pens.name}: Rs {pens.total:.2f}")   # Pen: Rs 30.00
print(f"{bag.name}: Rs {bag.total:.2f}")     # Bag: Rs 899.50
