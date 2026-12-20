# A visitor list with repeats; set() counts how many different people
visits = ["u1", "u2", "u1", "u3", "u2", "u1", "u4"]
unique_visitors = set(visits)

print("Total visits:", len(visits))
print("Unique visitors:", len(unique_visitors))
