# __post_init__ runs right after the object is created, so check values there
from dataclasses import dataclass


@dataclass
class Product:
    name: str
    price: float

    def __post_init__(self):
        if self.price < 0:
            raise ValueError("Price cannot be negative")


for price in [10, -5]:
    try:
        print("Created:", Product("Pen", price))
    except ValueError as error:
        print("Refused:", error)
