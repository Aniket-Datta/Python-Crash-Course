# sum() over a generator expression counts matching characters
word = "comprehension"
vowels = sum(1 for letter in word if letter in "aeiou")
print("Vowels:", vowels)   # 5
