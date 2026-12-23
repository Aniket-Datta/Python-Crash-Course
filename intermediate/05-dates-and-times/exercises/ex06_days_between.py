# Subtracting two dates gives a timedelta; read its .days
from datetime import date

start = date(2024, 1, 1)
end = date(2024, 3, 1)
print((end - start).days, "days")   # 60 days
