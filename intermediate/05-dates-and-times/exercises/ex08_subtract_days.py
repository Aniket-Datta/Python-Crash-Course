# Subtract days from a date with timedelta
from datetime import date, timedelta

d = date(2024, 5, 8)
print(d - timedelta(days=7))   # 2024-05-01
