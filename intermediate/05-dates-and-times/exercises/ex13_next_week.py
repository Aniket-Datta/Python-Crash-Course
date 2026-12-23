# Add a week with timedelta(days=7)
from datetime import date, timedelta

d = date(2024, 5, 1)
print("Next week:", d + timedelta(days=7))   # 2024-05-08
