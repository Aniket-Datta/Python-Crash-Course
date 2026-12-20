# Count how many DIFFERENT words a sentence has
sentence = "the cat and the dog and the bird"
unique_words = set(sentence.split())  # .split() breaks it into words

print("Unique words:", len(unique_words))
