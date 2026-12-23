# Merge two lists into one duplicate-free, sorted collection
list_a = [1, 2, 3, 4]
list_b = [3, 4, 5, 6]
merged = set(list_a) | set(list_b)
print(sorted(merged))   # [1, 2, 3, 4, 5, 6]
