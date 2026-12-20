# Combine random and statistics
import random
from statistics import mean

numbers = [random.randint(1, 100) for _ in range(10)]
print("Numbers:", numbers)
print("Mean:", round(mean(numbers), 1))
