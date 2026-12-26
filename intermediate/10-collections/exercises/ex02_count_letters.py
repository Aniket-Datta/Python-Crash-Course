# A string is a sequence of letters, so Counter can count them too
from collections import Counter

word = "banana"
counts = Counter(word)

for letter, number in counts.items():
    print(f"{letter}: {number}")   # b 1, a 3, n 2
