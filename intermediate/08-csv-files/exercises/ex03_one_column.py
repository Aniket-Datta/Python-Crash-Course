# Each row is a list, so row[0] is the first column
import csv
import io

data = io.StringIO("name,age\nAsha,20\nRavi,22\nMeera,21\n")
reader = csv.reader(data)
next(reader)   # skip the header

for row in reader:
    print(row[0])
