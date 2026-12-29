# Compare the two ends, then check the part in the middle
def is_palindrome(text):
    if len(text) <= 1:
        return True
    if text[0] != text[-1]:
        return False
    return is_palindrome(text[1:-1])   # without the first and last letters


for word in ["level", "noon", "python"]:
    print(word, is_palindrome(word))   # True, True, False
