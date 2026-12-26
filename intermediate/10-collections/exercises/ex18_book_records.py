# A list of namedtuples is like a small table with named columns
from collections import namedtuple

Book = namedtuple("Book", ["title", "pages"])

books = [
    Book("Dune", 412),
    Book("Animal Farm", 112),
    Book("Emma", 474),
    Book("The Hobbit", 300),
]

for book in books:
    if book.pages > 300:
        print(f"{book.title}: {book.pages} pages")   # Dune and Emma
