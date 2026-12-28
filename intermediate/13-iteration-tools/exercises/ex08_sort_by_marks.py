# The lambda picks the marks out of each (name, marks) tuple
students = [("Asha", 82), ("Ravi", 75), ("Meera", 90)]

ranked = sorted(students, key=lambda student: student[1], reverse=True)

for name, marks in ranked:
    print(f"{marks} {name}")   # 90 Meera, 82 Asha, 75 Ravi
