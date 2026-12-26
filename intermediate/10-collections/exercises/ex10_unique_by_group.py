# defaultdict(set) ignores repeats inside each group
from collections import defaultdict

visits = [
    ("India", "Delhi"),
    ("Japan", "Tokyo"),
    ("India", "Mumbai"),
    ("India", "Delhi"),     # a repeat
    ("Japan", "Osaka"),
]

cities = defaultdict(set)
for country, city in visits:
    cities[country].add(city)

for country, names in cities.items():
    print(f"{country}: {sorted(names)}")   # sorted, because sets have no order
