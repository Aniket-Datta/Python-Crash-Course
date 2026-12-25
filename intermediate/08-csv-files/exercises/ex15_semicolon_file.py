# delimiter tells the reader which character separates the values
import csv
import io

data = io.StringIO("name;city\nAsha;Kolkata\nRavi;Delhi\n")

for row in csv.reader(data, delimiter=";"):
    print(row)
