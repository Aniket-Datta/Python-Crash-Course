# [,;] is a comma or a semicolon; \s* also removes any spaces after it
import re

text = "red, green;blue"
colors = re.split(r"[,;]\s*", text)
print(colors)   # ['red', 'green', 'blue']
