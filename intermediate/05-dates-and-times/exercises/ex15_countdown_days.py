# Days left until a deadline, from a fixed "today"
from datetime import date

today = date(2024, 5, 1)
deadline = date(2024, 5, 31)
print((deadline - today).days, "days left")   # 30 days left
