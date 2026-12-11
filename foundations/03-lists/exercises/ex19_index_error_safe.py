# Valid indexes go from 0 to len(list) - 1.
# planets[4] here would crash with IndexError: list index out of range
planets = ["Mercury", "Venus", "Earth", "Mars"]

last_index = len(planets) - 1
print("Number of items:", len(planets))
print("Last valid index:", last_index)
print("Item at last valid index:", planets[last_index])
