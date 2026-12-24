# Walk through May 2024 and count the Monday-Friday days
from datetime import date, timedelta

day = date(2024, 5, 1)
weekdays = 0

while day.month == 5:          # stops when we reach June
    if day.weekday() < 5:      # 0-4 is Monday to Friday
        weekdays += 1
    day += timedelta(days=1)

print(f"Weekdays in May 2024: {weekdays}")   # 23
