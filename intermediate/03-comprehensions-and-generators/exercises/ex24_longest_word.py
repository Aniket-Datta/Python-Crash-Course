# A generator expression can feed a built-in like max
words = ["cat", "elephant", "dog", "butterfly"]
longest = max(len(word) for word in words)
print("Longest length:", longest)   # 9
