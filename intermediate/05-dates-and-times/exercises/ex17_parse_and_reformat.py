# Parse one format with strptime, print another with strftime
from datetime import datetime

d = datetime.strptime("01/05/2024", "%d/%m/%Y")
print(d.strftime("%B %d, %Y"))   # May 01, 2024
