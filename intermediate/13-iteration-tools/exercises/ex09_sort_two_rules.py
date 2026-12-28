# A tuple key gives two rules: marks first, then name if marks are equal
students = [("Ravi", 75), ("Meera", 90), ("Amit", 75), ("Asha", 90)]

# The minus sign puts the biggest marks first
ranked = sorted(students, key=lambda student: (-student[1], student[0]))

for name, marks in ranked:
    print(f"{marks} {name}")   # Asha, Meera, Amit, Ravi
