# [aeiou] matches any one character from the set
import re

word = "programming"
vowels = re.findall(r"[aeiou]", word)
print(vowels)                          # ['o', 'a', 'i']
print(f"{len(vowels)} vowels in {word}")
