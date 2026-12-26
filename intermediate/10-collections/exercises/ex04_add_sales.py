# + adds the counts of matching items together
from collections import Counter

monday = Counter(pen=5, book=2)
tuesday = Counter(pen=3, bag=1)

total = monday + tuesday
for item, number in total.items():
    print(f"{item}: {number}")   # pen 8, book 2, bag 1
