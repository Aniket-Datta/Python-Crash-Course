# Count each letter in a word, ignoring case
word = "Mississippi"
counts = {}

for letter in word.lower():
    counts[letter] = counts.get(letter, 0) + 1

for letter in sorted(counts):  # looping a dict in sorted order gives sorted keys
    print(f"{letter}: {counts[letter]}")
