# print(object) uses __str__, but a list shows its items with __repr__
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __str__(self):
        return f"{self.title} ({self.pages} pages)"

    def __repr__(self):
        return f"Book('{self.title}', {self.pages})"


book = Book("Dune", 412)
print(book)     # Dune (412 pages)
print([book])   # [Book('Dune', 412)]
