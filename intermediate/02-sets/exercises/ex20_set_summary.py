# A full summary of two sets
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Set A:", sorted(a))
print("Set B:", sorted(b))
print("Union:", sorted(a | b))
print("Intersection:", sorted(a & b))
print("A - B:", sorted(a - b))
print("Sizes:", len(a), "and", len(b))
