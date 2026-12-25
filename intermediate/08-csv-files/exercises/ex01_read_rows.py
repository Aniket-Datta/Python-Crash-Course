# csv.reader gives each row as a list of strings
import csv
import io

# StringIO makes a string act like an open file
data = io.StringIO("name,marks\nAsha,90\nRavi,75\n")

for row in csv.reader(data):
    print(row)
