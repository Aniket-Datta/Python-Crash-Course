# Combine strftime and date subtraction in one summary
from datetime import date

event = date(2024, 5, 1)
today = date(2024, 4, 1)
print("Event:", event.strftime("%A, %B %d, %Y"))
print("Days away:", (event - today).days)   # 30
