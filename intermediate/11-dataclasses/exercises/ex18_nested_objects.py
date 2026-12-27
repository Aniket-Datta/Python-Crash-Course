# A field can hold another dataclass object
from dataclasses import dataclass


@dataclass
class Address:
    street: str
    city: str


@dataclass
class Person:
    name: str
    address: Address


asha = Person("Asha", Address("12 Lake Road", "Kolkata"))

print(asha.address.city)   # Kolkata - go in one step at a time
print(f"{asha.name} lives at {asha.address.street}, {asha.address.city}.")
