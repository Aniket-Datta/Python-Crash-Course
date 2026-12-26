# Undo removes the newest word: last in, first out
from collections import deque

typed = deque()
for word in ["I", "love", "pythn"]:
    typed.append(word)
print("Typed:", " ".join(typed))        # I love pythn

undone = typed.pop()                    # pop takes from the end
print("Undo: ", undone)                 # pythn
print("Now:  ", " ".join(typed))        # I love
