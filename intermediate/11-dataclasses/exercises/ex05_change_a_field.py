# Fields are normal attributes, so you can change them
from dataclasses import dataclass


@dataclass
class Player:
    name: str
    score: int = 0


player = Player("Asha")
print(player)        # Player(name='Asha', score=0)

player.score = 50
print(player)        # Player(name='Asha', score=50)

player.score += 10
print(player)        # Player(name='Asha', score=60)
