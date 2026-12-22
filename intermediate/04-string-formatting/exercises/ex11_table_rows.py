# Align columns by giving each field a fixed width
rows = [("Asha", 88), ("Ravi", 72), ("Meera", 95)]

for name, score in rows:
    print(f"{name:<8}{score:>5}")
