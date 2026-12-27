# A dataclass can have methods, just like a normal class
from dataclasses import dataclass


@dataclass
class Pet:
    name: str
    kind: str
    age: int

    def describe(self):
        return f"{self.name} is a {self.age}-year-old {self.kind}."


pets = [Pet("Milo", "dog", 3), Pet("Luna", "cat", 5)]

for pet in pets:
    print(pet.describe())
