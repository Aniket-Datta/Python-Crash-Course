# asdict turns the fields into keys and values
from dataclasses import dataclass, asdict


@dataclass
class User:
    name: str
    city: str


asha = User("Asha", "Kolkata")
data = asdict(asha)

print(data)           # {'name': 'Asha', 'city': 'Kolkata'}
print(data["city"])   # Kolkata
