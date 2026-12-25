# Hours are 00-19 or 20-23, and minutes are 00-59
import re

pattern = r"([01]\d|2[0-3]):[0-5]\d"

for time in ["09:30", "23:59", "24:00", "12:75", "7:15"]:
    if re.fullmatch(pattern, time):
        print(f"{time} is a valid time")
    else:
        print(f"{time} is not valid")
