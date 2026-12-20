# Use two modules together: pick a radius, then compute the circle's area
import math
import random

radius = random.randint(1, 10)
area = math.pi * radius ** 2
print(f"Radius {radius} -> area {round(area, 2)}")
