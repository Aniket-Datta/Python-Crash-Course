# next() takes the first row, so the loop starts at the data
import csv
import io

data = io.StringIO("city,state\nPune,Maharashtra\nKochi,Kerala\n")
reader = csv.reader(data)

header = next(reader)
print("Header:", header)

for row in reader:
    print("Row:", row)
