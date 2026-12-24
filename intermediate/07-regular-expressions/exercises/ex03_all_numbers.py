# findall returns every match in a list (as strings)
import re

text = "I bought 3 pens, 12 books and 1 bag"
numbers = re.findall(r"\d+", text)
print(numbers)   # ['3', '12', '1']
