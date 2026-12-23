# strftime("%B") gives the full month name
from datetime import date

d = date(2024, 5, 1)
print(d.strftime("%B"))   # May
