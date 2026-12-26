# The same grouping twice: defaultdict saves the "is the key there?" check
from collections import defaultdict

words = ["cat", "lion", "dog", "bear", "tiger"]

normal = {}
for word in words:
    if len(word) not in normal:
        normal[len(word)] = []     # we must create the list ourselves
    normal[len(word)].append(word)

easy = defaultdict(list)
for word in words:
    easy[len(word)].append(word)   # the list is created for us

print(normal)
print(dict(easy))
print("Same result:", normal == easy)   # True
