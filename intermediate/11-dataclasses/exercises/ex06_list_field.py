# default_factory=list gives every cart its own new list
from dataclasses import dataclass, field


@dataclass
class Cart:
    owner: str
    items: list = field(default_factory=list)


asha = Cart("Asha")
ravi = Cart("Ravi")

asha.items.append("pen")
asha.items.append("book")

print(asha)   # Cart(owner='Asha', items=['pen', 'book'])
print(ravi)   # Cart(owner='Ravi', items=[])  - not affected
