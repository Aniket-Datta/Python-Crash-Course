# {6,} with nothing after the comma means "6 or more"
import re

text = "The quick brown elephant jumped over a sleeping tortoise"
print(re.findall(r"\b\w{6,}\b", text))
# ['elephant', 'jumped', 'sleeping', 'tortoise']
