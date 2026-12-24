# The | sign means "or"
import re

text = "A dog chased a cat, then the cat chased a bird"
print(re.findall(r"cat|dog", text))   # ['dog', 'cat', 'cat']
