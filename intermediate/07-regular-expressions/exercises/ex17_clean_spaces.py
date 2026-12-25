# \s+ matches a whole run of spaces, so each run becomes one space
import re

text = "Too   many    spaces  here"
print(re.sub(r"\s+", " ", text))   # Too many spaces here
