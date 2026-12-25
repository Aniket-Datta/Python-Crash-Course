# Named groups pull the quantity, item and price out of each order
import re

orders = ["2 x Pen @ 10", "1 x Bag @ 900", "three books", "4 x Ruler @ 15"]
pattern = r"(?P<quantity>\d+) x (?P<item>\w+) @ (?P<price>\d+)"

total = 0
for order in orders:
    match = re.fullmatch(pattern, order)
    if match is None:
        print(f"Cannot read: {order}")
        continue
    cost = int(match.group("quantity")) * int(match.group("price"))
    total += cost
    print(f"{match.group('item')}: {cost}")

print(f"Total: {total}")   # Total: 980
