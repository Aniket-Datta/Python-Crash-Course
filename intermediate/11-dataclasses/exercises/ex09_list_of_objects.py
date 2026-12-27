# Keep many objects in a list and pick some of them with if
from dataclasses import dataclass


@dataclass
class Student:
    name: str
    marks: int


students = [
    Student("Asha", 90),
    Student("Ravi", 75),
    Student("Meera", 80),
    Student("Amit", 62),
]

print("Scored 80 or more:")
for student in students:
    if student.marks >= 80:
        print(f"- {student.name} ({student.marks})")   # Asha and Meera
