# In a leap year, the day after Feb 28 is still in February
from datetime import date, timedelta

for year in [2023, 2024]:
    next_day = date(year, 2, 28) + timedelta(days=1)
    if next_day.month == 2:
        print(f"{year} is a leap year")
    else:
        print(f"{year} is not a leap year")
