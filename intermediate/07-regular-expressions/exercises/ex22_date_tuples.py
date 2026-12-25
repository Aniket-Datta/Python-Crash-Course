# With several groups, findall gives a list of tuples
import re

text = "Start: 01/05/2024, end: 15/08/2024"
dates = re.findall(r"(\d{2})/(\d{2})/(\d{4})", text)
print(dates)   # [('01', '05', '2024'), ('15', '08', '2024')]

for day, month, year in dates:
    print(f"{year}-{month}-{day}")
