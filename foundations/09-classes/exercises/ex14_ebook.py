class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def description(self):
        return f"{self.title} by {self.author} ({self.pages} pages)"


class Ebook(Book):
    def __init__(self, title, author, pages, file_size_mb):
        super().__init__(title, author, pages)
        self.file_size_mb = file_size_mb

    def description(self):
        base = super().description()
        return f"{base} [ebook {self.file_size_mb} MB]"


book = Book("Python Basics", "A. Author", 250)
ebook = Ebook("Python Basics", "A. Author", 250, 5)
print(book.description())
print(ebook.description())
