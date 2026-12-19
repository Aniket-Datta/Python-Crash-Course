# random.sample picks several UNIQUE items (no repeats)
import random

ticket = random.sample(range(1, 50), 3)  # 3 unique numbers from 1-49
print("Your lottery numbers:", ticket)
