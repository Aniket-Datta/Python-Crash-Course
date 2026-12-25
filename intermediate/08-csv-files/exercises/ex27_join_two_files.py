# Load one file into a dictionary, then look things up from the other
import csv
import io

marks_file = io.StringIO("name,marks\nAsha,90\nRavi,75\nMeera,82\n")
city_file = io.StringIO("name,city\nRavi,Delhi\nAsha,Kolkata\n")

cities = {}
for row in csv.DictReader(city_file):
    cities[row["name"]] = row["city"]

for row in csv.DictReader(marks_file):
    city = cities.get(row["name"], "unknown")   # Meera has no city listed
    print(f"{row['name']} ({city}): {row['marks']}")
