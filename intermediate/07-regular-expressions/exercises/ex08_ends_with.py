# \. is a real dot and $ means "at the end of the text"
import re

files = ["main.py", "notes.txt", "test.py", "main.py.bak", "happy"]

for name in files:
    if re.search(r"\.py$", name):
        print(name)   # main.py and test.py
