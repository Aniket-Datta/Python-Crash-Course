# zip takes one item from each list at the same time
names = ["Asha", "Ravi", "Meera"]
marks = [90, 75, 82]

for name, mark in zip(names, marks):
    print(f"{name}: {mark}")
