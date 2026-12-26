# The same class written twice: by hand, then as a dataclass
from dataclasses import dataclass


class DogByHand:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"DogByHand(name={self.name!r}, age={self.age!r})"   # !r adds the quotes

    def __eq__(self, other):
        return self.name == other.name and self.age == other.age


@dataclass
class Dog:
    name: str
    age: int


print(DogByHand("Milo", 3))   # DogByHand(name='Milo', age=3)
print(Dog("Milo", 3))         # Dog(name='Milo', age=3)

print(DogByHand("Milo", 3) == DogByHand("Milo", 3))   # True
print(Dog("Milo", 3) == Dog("Milo", 3))               # True
