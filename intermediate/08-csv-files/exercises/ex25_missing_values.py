# An empty cell is read as "", which counts as False in an if
import csv
import io

data = io.StringIO("name,marks\nAsha,90\nRavi,\nMeera,80\n")

marks = []
for row in csv.DictReader(data):
    if row["marks"]:
        marks.append(int(row["marks"]))
    else:
        print(f"{row['name']}: marks not given")

print("Average:", sum(marks) / len(marks))   # 85.0
