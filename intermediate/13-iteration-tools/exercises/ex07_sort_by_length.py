# key=len sorts by the length of each word, not by the alphabet
words = ["banana", "fig", "cherry", "kiwi", "apple"]

print(sorted(words))            # A to Z
print(sorted(words, key=len))   # shortest to longest
