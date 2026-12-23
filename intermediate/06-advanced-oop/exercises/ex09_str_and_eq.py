# A class can define several dunder methods together
class Book:
    def __init__(self, title):
        self.title = title

    def __str__(self):
        return f"Book: {self.title}"

    def __eq__(self, other):
        return self.title == other.title


print(Book("Python"))                     # Book: Python
print(Book("Python") == Book("Python"))   # True
