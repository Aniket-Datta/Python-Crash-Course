# Days between a birthday and a fixed reference date
from datetime import date

birthday = date(2000, 6, 15)
reference = date(2024, 6, 15)
print((reference - birthday).days, "days old")
