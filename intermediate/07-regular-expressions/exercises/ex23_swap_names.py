# In the new text, \1 and \2 put back what the groups captured
import re

names = ["Lovelace, Ada", "Turing, Alan"]

for name in names:
    print(re.sub(r"(\w+), (\w+)", r"\2 \1", name))   # Ada Lovelace, Alan Turing
