# Put the marks first in each tuple, because sort compares the first value
import csv
import io

data = io.StringIO("name,marks\nAsha,88\nRavi,95\nMeera,72\n")

students = []
for row in csv.DictReader(data):
    students.append((int(row["marks"]), row["name"]))

students.sort(reverse=True)   # highest first
for marks, name in students:
    print(name, marks)
