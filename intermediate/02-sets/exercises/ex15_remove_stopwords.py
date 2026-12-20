# Remove common "stopwords" using set difference
words = {"the", "quick", "brown", "fox", "is", "a", "fox"}
stopwords = {"the", "is", "a"}

meaningful = words - stopwords
print("Kept words:", sorted(meaningful))
