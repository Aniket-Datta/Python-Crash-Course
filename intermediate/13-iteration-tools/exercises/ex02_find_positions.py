# Without start, enumerate counts from 0, just like list indexes
colors = ["red", "blue", "red", "green", "red"]

positions = []
for index, color in enumerate(colors):
    if color == "red":
        positions.append(index)

print("red is at:", positions)   # [0, 2, 4]
