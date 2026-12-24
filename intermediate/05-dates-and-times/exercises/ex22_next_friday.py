# Step forward one day at a time until we reach a Friday
from datetime import date, timedelta

start = date(2024, 5, 1)             # a Wednesday
day = start + timedelta(days=1)      # begin with the day after

while day.weekday() != 4:            # Monday is 0, so Friday is 4
    day += timedelta(days=1)

print(f"First Friday after {start}: {day}")   # 2024-05-03
