# defaultdict(int) starts every new key at 0, ready for adding
from collections import defaultdict

spending = [("food", 120), ("travel", 60), ("food", 80), ("books", 250), ("travel", 40)]

totals = defaultdict(int)
for category, amount in spending:
    totals[category] += amount

for category, total in totals.items():
    print(f"{category}: Rs {total}")   # food 200, travel 100, books 250
