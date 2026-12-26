# size is "small" unless we say something else
from dataclasses import dataclass


@dataclass
class Drink:
    name: str
    size: str = "small"   # fields with a default come last


drinks = [Drink("Tea"), Drink("Coffee", "large"), Drink("Juice", size="medium")]

for drink in drinks:
    print(f"{drink.name}: {drink.size}")
