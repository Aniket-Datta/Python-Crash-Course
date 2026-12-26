# update adds more items to a counter you already have
from collections import Counter

morning = ["tea", "coffee", "tea"]
evening = ["tea", "juice", "coffee"]

counts = Counter(morning)
print("Morning:", dict(counts))   # tea 2, coffee 1

counts.update(evening)
print("All day:", dict(counts))   # tea 3, coffee 2, juice 1
