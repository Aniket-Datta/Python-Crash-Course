# ( ) captures a part of the match; read the parts with .group(1), .group(2)
import re

match = re.search(r"(\d+)-(\d+)", "Pages 12-30")
if match:
    first = int(match.group(1))
    last = int(match.group(2))
    print(f"From {first} to {last}")
    print(f"{last - first + 1} pages")   # 19 - both end pages count
