# Each student maps to a list of marks
students = {
    "asha": [88, 92, 79],
    "ravi": [70, 65, 80],
    "meera": [95, 91, 100],
}

for name, marks in students.items():
    average = sum(marks) / len(marks)
    print(f"{name.title()}: average {round(average, 1)}")
