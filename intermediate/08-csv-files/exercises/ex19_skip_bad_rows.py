# int() raises ValueError for text like "absent", so catch it and move on
import csv
import io

data = io.StringIO("name,marks\nAsha,90\nRavi,absent\nMeera,82\n")

total = 0
for row in csv.DictReader(data):
    try:
        total += int(row["marks"])
    except ValueError:
        print(f"Skipped {row['name']}: '{row['marks']}' is not a number")

print("Total:", total)   # 172
