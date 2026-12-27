# frozen=True means the fields cannot be changed later
from dataclasses import dataclass, FrozenInstanceError


@dataclass(frozen=True)
class Point:
    x: int
    y: int


p = Point(1, 2)

try:
    p.x = 5
except FrozenInstanceError:
    print("Sorry, a frozen object cannot be changed.")

print(p)   # Point(x=1, y=2)  - still the same
