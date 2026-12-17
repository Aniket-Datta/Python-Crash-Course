# A palindrome reads the same backwards; [::-1] reverses a string
def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]


for word in ["level", "Python", "Madam", "hello"]:
    print(f"{word}: {is_palindrome(word)}")
