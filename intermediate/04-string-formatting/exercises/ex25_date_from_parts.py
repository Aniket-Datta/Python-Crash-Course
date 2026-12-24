# Pad the day and month to 2 digits, then join the parts with "/"
day = 5
month = 3
year = 2024

parts = [f"{day:02}", f"{month:02}", str(year)]   # join needs strings
print("/".join(parts))   # 05/03/2024
