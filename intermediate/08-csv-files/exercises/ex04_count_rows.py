# Skip the header, then count what is left
import csv
import io

data = io.StringIO("item,price\nPen,10\nBook,45\nBag,900\n")
reader = csv.reader(data)
next(reader)

count = 0
for row in reader:
    count += 1

print(f"{count} data rows")   # 3 data rows
