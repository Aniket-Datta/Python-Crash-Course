# CSV values are text, so use int() before adding
import csv
import io

data = io.StringIO("name,marks\nAsha,90\nRavi,75\nMeera,82\n")
reader = csv.reader(data)
next(reader)

total = 0
for row in reader:
    total += int(row[1])

print("Total marks:", total)   # 247
