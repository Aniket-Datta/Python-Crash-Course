# \w+ picks out the words and leaves the punctuation behind
import re

text = "Tea or coffee? Tea, please. More tea!"

counts = {}
for word in re.findall(r"\w+", text.lower()):
    counts[word] = counts.get(word, 0) + 1

print(counts)   # {'tea': 3, 'or': 1, 'coffee': 1, 'please': 1, 'more': 1}
