# any: at least one is True. all: every one is True
classes = {
    "Class A": [90, 75, 32],
    "Class B": [66, 81, 58],
}

for name, marks in classes.items():
    print(name)
    print("  Did anyone fail?", any(mark < 40 for mark in marks))
    print("  Did everyone pass?", all(mark >= 40 for mark in marks))
