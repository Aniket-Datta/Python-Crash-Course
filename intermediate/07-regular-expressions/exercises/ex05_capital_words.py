# [A-Z] is one capital letter, \w* is the rest of the word
import re

text = "Asha and Ravi went to Delhi by train"
print(re.findall(r"\b[A-Z]\w*", text))   # ['Asha', 'Ravi', 'Delhi']
