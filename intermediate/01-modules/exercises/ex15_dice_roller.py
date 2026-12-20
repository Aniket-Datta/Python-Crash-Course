# Roll two dice five times and print each total
import random

for roll in range(1, 6):
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    print(f"Roll {roll}: {die1} + {die2} = {die1 + die2}")
