# strptime reads text into a datetime
from datetime import datetime

d = datetime.strptime("2024-05-01", "%Y-%m-%d")
print(d.year)   # 2024
