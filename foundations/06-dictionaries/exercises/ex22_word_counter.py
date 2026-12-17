# Count each word using get(word, 0) to start new words at 0
sentence = "the cat sat on the mat the cat ran"
counts = {}

for word in sentence.split():  # .split() breaks the sentence into words
    counts[word] = counts.get(word, 0) + 1

print(counts)
