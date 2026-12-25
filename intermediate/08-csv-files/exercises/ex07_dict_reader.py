# DictReader uses the header as keys, so columns are read by name
import csv
import io

data = io.StringIO("name,marks\nAsha,90\nRavi,75\n")

for row in csv.DictReader(data):
    print(f"{row['name']} scored {row['marks']}")
