# ^ means "at the start of the text"
import re

lines = [
    "Error: file missing",
    "All good",
    "No Error here",
    "Error: disk full",
]

for line in lines:
    if re.search(r"^Error", line):
        print(line)   # only the first and last lines
