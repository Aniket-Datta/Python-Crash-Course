# Keep only the rows that pass a test
import csv
import io

data = io.StringIO("name,marks\nAsha,90\nRavi,75\nMeera,80\n")

for row in csv.DictReader(data):
    if int(row["marks"]) >= 80:
        print(row["name"], row["marks"])   # Asha 90, then Meera 80
