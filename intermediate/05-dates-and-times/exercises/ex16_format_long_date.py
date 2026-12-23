# "%B %d, %Y" gives a long, readable date
from datetime import date

d = date(2024, 5, 1)
print(d.strftime("%B %d, %Y"))   # May 01, 2024
