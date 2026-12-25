# Read every column but write only the ones we want
import csv
import io

data = io.StringIO("name,age,city\nAsha,20,Kolkata\nRavi,22,Delhi\n")
output = io.StringIO()
writer = csv.writer(output)

writer.writerow(["name", "city"])
for row in csv.DictReader(data):
    writer.writerow([row["name"], row["city"]])

print(output.getvalue())
