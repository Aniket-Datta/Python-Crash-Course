# A dataclass compares the fields, so you don't have to write __eq__
from dataclasses import dataclass


@dataclass
class Point:
    x: int
    y: int


a = Point(1, 2)
b = Point(1, 2)
c = Point(5, 2)

print(a == b)   # True  - every field is equal
print(a == c)   # False - x is different
print(a is b)   # False - they are still two separate objects
