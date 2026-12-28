# product gives every way to pick one item from each list
from itertools import product

shirts = ["red shirt", "blue shirt", "white shirt"]
trousers = ["jeans", "black trousers"]

outfits = list(product(shirts, trousers))
for shirt, trouser in outfits:
    print(f"{shirt} + {trouser}")

print(len(outfits), "outfits")   # 3 x 2 = 6
