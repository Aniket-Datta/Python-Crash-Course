# Build a list of lengths with a comprehension, then show the pairs
names = ["Asha", "Ravi", "Meera", "Dev"]
lengths = [len(name) for name in names]

for i in range(len(names)):
    print(f"{names[i]} has {lengths[i]} letters.")
