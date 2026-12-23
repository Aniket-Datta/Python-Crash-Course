# Days from the first to the last day of a year
from datetime import date

start = date(2024, 1, 1)
end = date(2024, 12, 31)
print((end - start).days, "days")   # 365 (Dec 31 minus Jan 1)
