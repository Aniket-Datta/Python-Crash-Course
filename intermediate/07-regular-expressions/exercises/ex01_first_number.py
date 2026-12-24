# \d+ means "one or more digits"; search stops at the first match
import re

match = re.search(r"\d+", "Bus 45 leaves in 10 minutes")
if match:
    print(match.group())   # 45
