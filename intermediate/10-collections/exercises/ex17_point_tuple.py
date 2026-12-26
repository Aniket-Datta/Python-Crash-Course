# A namedtuple lets you use names instead of index numbers
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)

print(p)              # Point(x=3, y=4)
print("x is", p.x)
print("y is", p.y)
print(p.x == p[0])    # True - the index still works too
