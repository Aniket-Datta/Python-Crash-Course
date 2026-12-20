# One script using three standard-library modules together
import math
import random
from statistics import mean

numbers = [random.randint(1, 50) for _ in range(5)]
print("Numbers:", numbers)
print("Mean:", round(mean(numbers), 1))
print("Largest square root:", round(math.sqrt(max(numbers)), 2))
