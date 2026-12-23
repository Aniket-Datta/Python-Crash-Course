# A @classmethod can act as an alternative constructor (gets cls)
class Pizza:
    def __init__(self, toppings):
        self.toppings = toppings

    @classmethod
    def margherita(cls):
        return cls(["cheese", "tomato"])


p = Pizza.margherita()
print(p.toppings)   # ['cheese', 'tomato']
