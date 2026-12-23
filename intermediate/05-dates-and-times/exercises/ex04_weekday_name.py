# strftime("%A") gives the full weekday name
from datetime import date

d = date(2024, 5, 1)
print(d.strftime("%A"))   # Wednesday
