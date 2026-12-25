# Quotes protect a comma inside a value; split(",") does not know that
import csv
import io

line = 'Asha,"Kolkata, India"'

print(line.split(","))   # 3 pieces - the city is cut in two
for row in csv.reader(io.StringIO(line)):
    print(row)           # ['Asha', 'Kolkata, India']
