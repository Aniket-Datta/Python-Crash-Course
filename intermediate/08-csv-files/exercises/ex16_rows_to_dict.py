# Turn two columns into a dictionary for quick lookups
import csv
import io

data = io.StringIO("name,marks\nAsha,90\nRavi,75\nMeera,82\n")

marks = {}
for row in csv.DictReader(data):
    marks[row["name"]] = int(row["marks"])

print(marks)            # {'Asha': 90, 'Ravi': 75, 'Meera': 82}
print(marks["Meera"])   # 82
