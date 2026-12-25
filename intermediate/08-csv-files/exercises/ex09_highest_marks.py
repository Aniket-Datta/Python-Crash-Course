# Remember the best row seen so far while looping
import csv
import io

data = io.StringIO("name,marks\nAsha,88\nRavi,95\nMeera,82\n")

best_name = ""
best_marks = -1
for row in csv.DictReader(data):
    marks = int(row["marks"])
    if marks > best_marks:
        best_name = row["name"]
        best_marks = marks

print(f"{best_name} has the highest marks: {best_marks}")   # Ravi, 95
