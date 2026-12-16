# A tuple can't be changed item by item, but you can reassign the whole thing
menu = ("dosa", "idli", "vada", "poori", "upma")
print("Original menu:")
for dish in menu:
    print("-", dish)

# The chef swaps two dishes by building a new tuple
menu = ("dosa", "idli", "paratha", "poori", "pongal")
print("Updated menu:")
for dish in menu:
    print("-", dish)
