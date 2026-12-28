# filter keeps the items where the function returns True
words = ["sun", "planet", "star", "comet", "moon"]

long_words = list(filter(lambda word: len(word) > 4, words))
print(long_words)   # ['planet', 'comet']
