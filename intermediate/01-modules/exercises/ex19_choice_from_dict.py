# random.choice needs a list, so turn the dict keys into a list first
import random

capitals = {"India": "New Delhi", "Japan": "Tokyo", "France": "Paris"}
country = random.choice(list(capitals.keys()))
print(f"Quiz: what is the capital of {country}? ({capitals[country]})")
