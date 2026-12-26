# - takes away counts and drops anything that reaches 0
from collections import Counter

stock = Counter(pen=10, book=4, bag=2)
sold = Counter(pen=6, book=1, bag=2)

left = stock - sold
for item, number in left.items():
    print(f"{item}: {number} left")

print("bag:", left["bag"])   # 0 - sold out, so it is not in the loop
