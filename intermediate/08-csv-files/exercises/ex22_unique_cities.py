# A set drops the repeated cities
import csv
import io

data = io.StringIO("name,city\nAsha,Kolkata\nRavi,Delhi\nMeera,Kolkata\nJohn,Pune\n")

cities = {row["city"] for row in csv.DictReader(data)}
print(sorted(cities))   # ['Delhi', 'Kolkata', 'Pune']
