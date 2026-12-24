# Sorting the text would compare the day first, so parse the dates instead
from datetime import datetime

texts = ["15/08/2024", "01/12/2023", "20/01/2024"]

dates = []
for text in texts:
    dates.append(datetime.strptime(text, "%d/%m/%Y"))

dates.sort()   # oldest first
for d in dates:
    print(d.strftime("%d/%m/%Y"))
