# Write a file, read it back as dictionaries, and summarise it
import csv
from pathlib import Path

path = Path("practice_class.csv")
students = [
    {"name": "Asha", "marks": 90},
    {"name": "Ravi", "marks": 35},
    {"name": "Meera", "marks": 82},
]

with open(path, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "marks"])
    writer.writeheader()
    writer.writerows(students)

with open(path, newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

path.unlink()   # delete the practice file

marks = [int(row["marks"]) for row in rows]
passed = [row["name"] for row in rows if int(row["marks"]) >= 40]

print("Students:", len(rows))                     # 3
print(f"Average: {sum(marks) / len(marks):.1f}")  # 69.0
print("Passed:", ", ".join(passed))               # Asha, Meera
