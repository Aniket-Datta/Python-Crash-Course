# Write a real CSV file, read it back, then delete it
import csv
from pathlib import Path

path = Path("practice_cities.csv")

# newline="" stops blank lines appearing on Windows
with open(path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["city", "state"])
    writer.writerow(["Pune", "Maharashtra"])
    writer.writerow(["Kochi", "Kerala"])

with open(path, newline="", encoding="utf-8") as file:
    for row in csv.reader(file):
        print(row)

path.unlink()   # delete the practice file
print("File still there?", path.exists())   # False
