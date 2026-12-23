# timedelta lets you add days to a date
from datetime import date, timedelta

d = date(2024, 1, 1)
print(d + timedelta(days=30))   # 2024-01-31
