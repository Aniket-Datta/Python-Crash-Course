# With one group, findall returns only the part inside the ( )
import re

post = "Day 40 of learning #python with #regex and #coffee"
print(re.findall(r"#(\w+)", post))   # ['python', 'regex', 'coffee']
