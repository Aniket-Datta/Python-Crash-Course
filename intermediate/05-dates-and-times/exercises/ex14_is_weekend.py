# weekday(): Monday is 0 ... Sunday is 6, so 5 and 6 are the weekend
from datetime import date

d = date(2024, 5, 4)        # a Saturday
print(d.weekday() >= 5)     # True
