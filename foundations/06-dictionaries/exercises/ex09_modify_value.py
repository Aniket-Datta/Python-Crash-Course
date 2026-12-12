# Change a value by assigning to an existing key
alien = {"color": "green", "x_position": 0}
print("Start x:", alien["x_position"])

alien["x_position"] = alien["x_position"] + 5
print("New x:", alien["x_position"])
