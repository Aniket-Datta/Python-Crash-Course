# A set comprehension keeps only the distinct word lengths
words = ["hi", "cat", "dog", "hello", "sun", "code"]
lengths = {len(word) for word in words}
print("Distinct lengths:", sorted(lengths))
