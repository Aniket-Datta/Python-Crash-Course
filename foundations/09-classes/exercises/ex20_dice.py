class Dice:
    def __init__(self, sides=6):
        self.sides = sides

    def roll(self):
        import random
        return random.randint(1, self.sides)

    def roll_many(self, times):
        rolls = [self.roll() for _ in range(times)]
        print(f"{times} rolls of d{self.sides}:", rolls)
        return rolls


import random
random.seed(42)

d6 = Dice()
d20 = Dice(20)
d6.roll_many(5)
d20.roll_many(3)
