# search returns None when nothing matches, so check before using .group()
import re

text = "No digits in here"
match = re.search(r"\d+", text)

if match:
    print(f"Found: {match.group()}")
else:
    print("Sorry, no number found.")
