# Seeding makes random give the SAME numbers every run (handy for testing)
import random

random.seed(42)
print(random.randint(1, 100))
print(random.randint(1, 100))
