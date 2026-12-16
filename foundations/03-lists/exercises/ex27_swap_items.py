# Swap two items by assigning both at once
items = ["first", "two", "three", "last"]
print("Before:", items)

items[0], items[-1] = items[-1], items[0]

print("After:", items)
