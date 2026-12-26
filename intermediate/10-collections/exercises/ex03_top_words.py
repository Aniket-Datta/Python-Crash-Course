# most_common(2) gives the 2 biggest counts as (word, count) tuples
from collections import Counter

sentence = "the cat and the dog and the bird"
counts = Counter(sentence.split())

for word, number in counts.most_common(2):
    print(f"{word}: {number}")   # the 3, and 2
