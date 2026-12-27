# replace makes a copy with some fields changed
from dataclasses import dataclass, replace


@dataclass
class User:
    name: str
    city: str


asha = User("Asha", "Kolkata")
moved = replace(asha, city="Delhi")

print("Original:", asha)    # city is still Kolkata
print("Copy:    ", moved)   # city is Delhi
