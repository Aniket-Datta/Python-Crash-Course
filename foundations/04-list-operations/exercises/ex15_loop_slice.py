# Loop over only part of a list by looping over a slice
players = ["Asha", "Ravi", "Meera", "Kabir", "Dev"]

print("Top 3 players:")
for player in players[:3]:
    print(player)
