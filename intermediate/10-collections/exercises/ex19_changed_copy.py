# A namedtuple cannot be changed, so _replace makes a changed copy
from collections import namedtuple

Product = namedtuple("Product", ["name", "price"])

pen = Product("Pen", 10)
new_pen = pen._replace(price=12)

print("Original:", pen)       # price is still 10
print("Copy:    ", new_pen)   # price is 12
