# Counter counts every item in a list for you
from collections import Counter

votes = ["tea", "coffee", "tea", "milk", "coffee", "tea"]
counts = Counter(votes)

for drink, number in counts.items():
    print(f"{drink}: {number}")   # tea 3, coffee 2, milk 1

print("juice:", counts["juice"])  # 0 - a missing item is not an error
