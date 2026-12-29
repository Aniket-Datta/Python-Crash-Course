# Reverse the rest of the word, then put the first letter at the end
def reverse(text):
    if len(text) <= 1:
        return text
    return reverse(text[1:]) + text[0]


print(reverse("python"))   # nohtyp
print(reverse("a"))        # a
