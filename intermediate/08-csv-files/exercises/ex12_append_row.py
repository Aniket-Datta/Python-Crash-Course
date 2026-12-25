# Mode "a" adds to the end of a file instead of replacing it
import csv
from pathlib import Path

path = Path("practice_tasks.csv")

with open(path, "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["task", "done"], ["Read", "yes"]])

with open(path, "a", newline="", encoding="utf-8") as file:
    csv.writer(file).writerow(["Practise", "no"])

with open(path, newline="", encoding="utf-8") as file:
    for row in csv.reader(file):
        print(row)   # the new row is last

path.unlink()   # delete the practice file
