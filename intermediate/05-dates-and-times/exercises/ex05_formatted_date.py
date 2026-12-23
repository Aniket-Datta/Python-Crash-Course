# strftime formats a date as dd/mm/yyyy text
from datetime import date

d = date(2024, 5, 1)
print(d.strftime("%d/%m/%Y"))   # 01/05/2024
