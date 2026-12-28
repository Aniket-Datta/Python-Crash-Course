# chain walks through several lists one after another
from itertools import chain

fruits = ["apple", "mango"]
vegetables = ["carrot"]
drinks = ["tea", "juice"]

for item in chain(fruits, vegetables, drinks):
    print(item)

print("Items:", len(list(chain(fruits, vegetables, drinks))))   # 5
