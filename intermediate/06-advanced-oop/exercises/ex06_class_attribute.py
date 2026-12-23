# A class attribute is shared by every instance
class Player:
    count = 0

    def __init__(self, name):
        self.name = name
        Player.count += 1


Player("A")
Player("B")
Player("C")
print(Player.count)   # 3
