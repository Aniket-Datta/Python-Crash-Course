# Points depend on the alien's color
aliens = ["green", "red", "yellow", "green", "red"]

for color in aliens:
    if color == "green":
        points = 5
    elif color == "yellow":
        points = 10
    else:
        points = 15
    print(f"{color} alien: {points} points")
