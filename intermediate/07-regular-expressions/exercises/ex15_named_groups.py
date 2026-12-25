# (?P<name>...) gives a group a name, which is easier to read than a number
import re

pattern = r"(?P<day>\d{2})-(?P<month>\d{2})-(?P<year>\d{4})"
match = re.fullmatch(pattern, "15-08-2024")

if match:
    print("Day:", match.group("day"))       # 15
    print("Month:", match.group("month"))   # 08
    print("Year:", match.group("year"))     # 2024
