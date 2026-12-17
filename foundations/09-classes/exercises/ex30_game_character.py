# A base class with two subclasses that attack differently
class Character:
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack

    def hit(self, other):
        other.health -= self.attack
        print(f"{self.name} hits {other.name} for {self.attack}. "
              f"{other.name} health: {other.health}")


class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=120, attack=25)  # super() sets up the base


class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=80, attack=35)


hero = Warrior("Conan")
enemy = Mage("Zara")

for round_number in range(1, 4):
    print(f"-- Round {round_number} --")
    hero.hit(enemy)
    enemy.hit(hero)
