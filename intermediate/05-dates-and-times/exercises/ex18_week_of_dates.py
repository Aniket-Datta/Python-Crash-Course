# Loop with timedelta to list a whole week of dates
from datetime import date, timedelta

start = date(2024, 5, 1)
for offset in range(7):
    print(start + timedelta(days=offset))
