# re.IGNORECASE treats upper and lower case as the same
import re

text = "Python is fun. I like python, and PYTHON likes me."
matches = re.findall(r"python", text, re.IGNORECASE)
print(matches)        # ['Python', 'python', 'PYTHON']
print(len(matches))   # 3
