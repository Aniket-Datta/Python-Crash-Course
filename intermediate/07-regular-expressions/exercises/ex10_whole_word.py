# \b is the edge of a word, so "cat" inside "category" is skipped
import re

text = "The cat sat in the category of cat toys"
print(len(re.findall(r"cat", text)))       # 3  - counts "category" too
print(len(re.findall(r"\bcat\b", text)))   # 2  - whole words only
