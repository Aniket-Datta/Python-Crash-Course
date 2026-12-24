# Subtracting two datetimes also gives a timedelta
from datetime import datetime

start = datetime(2024, 5, 1, 14, 30)
end = datetime(2024, 5, 1, 16, 15)

length = end - start
minutes = length.total_seconds() / 60    # the whole gap in seconds, then minutes
print(f"The meeting lasts {minutes:.0f} minutes.")   # 105 minutes
