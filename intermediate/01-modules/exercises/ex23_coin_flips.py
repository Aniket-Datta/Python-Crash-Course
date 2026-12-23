# random.choice inside a comprehension simulates coin flips
import random

flips = [random.choice(["Heads", "Tails"]) for _ in range(10)]
print(flips)
print("Heads count:", flips.count("Heads"))   # varies each run
