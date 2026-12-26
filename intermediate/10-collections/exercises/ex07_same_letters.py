# Two counters are equal when every letter has the same count
from collections import Counter

pairs = [("listen", "silent"), ("apple", "maple"), ("add", "dad")]

for first, second in pairs:
    if Counter(first) == Counter(second):
        print(f"{first} and {second} use the same letters")
    else:
        print(f"{first} and {second} are different")
