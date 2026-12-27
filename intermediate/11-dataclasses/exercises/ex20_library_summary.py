# A Library dataclass that holds a list of Book objects
from dataclasses import dataclass, field


@dataclass
class Book:
    title: str
    pages: int


@dataclass
class Library:
    name: str
    books: list = field(default_factory=list)

    def add(self, book):
        self.books.append(book)

    @property
    def total_pages(self):
        return sum(book.pages for book in self.books)


library = Library("City Library")
library.add(Book("Dune", 412))
library.add(Book("Emma", 474))
library.add(Book("Animal Farm", 112))

print(library.name)
for book in library.books:
    print(f"- {book.title:<12}{book.pages:>4} pages")
print(f"{len(library.books)} books, {library.total_pages} pages in total")   # 998
