# rotate(-1) moves the first player to the end
from collections import deque

players = deque(["Asha", "Ravi", "Meera"])

for round_number in range(1, 4):
    print(f"Round {round_number}: {players[0]} goes first {list(players)}")
    players.rotate(-1)
