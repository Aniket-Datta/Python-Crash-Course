# Keep only the words with more than 4 letters
words = ["cat", "hello", "sun", "python", "code"]
long_words = [word for word in words if len(word) > 4]
print(long_words)
