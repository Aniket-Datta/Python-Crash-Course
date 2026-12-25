# Read each row, add one more value, and write it out again
import csv
import io

data = io.StringIO("name,marks\nAsha,90\nRavi,35\nMeera,62\n")
output = io.StringIO()

reader = csv.reader(data)
writer = csv.writer(output)

writer.writerow(next(reader) + ["result"])   # header plus the new column
for row in reader:
    result = "pass" if int(row[1]) >= 40 else "fail"
    writer.writerow(row + [result])

print(output.getvalue())
