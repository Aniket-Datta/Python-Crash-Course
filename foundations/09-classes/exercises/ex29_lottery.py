# random.choice picks one random item from a list
import random  # the random module makes random choices

class Lottery:
    def __init__(self, pool):
        self.pool = pool

    def draw(self, count):
        return [random.choice(self.pool) for _ in range(count)]


pool = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0, "a", "b", "c", "d", "e"]
lottery = Lottery(pool)
ticket = lottery.draw(4)
print("Winning ticket:", ticket)
