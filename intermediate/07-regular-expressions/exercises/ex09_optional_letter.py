# u? means the "u" may be there or not
import re

text = "My favourite color is blue. Which colour do you like?"
print(re.findall(r"colou?r", text))   # ['color', 'colour']
