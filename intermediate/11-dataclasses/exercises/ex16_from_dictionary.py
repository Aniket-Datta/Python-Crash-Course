# ** passes a dictionary's keys and values as named arguments
from dataclasses import dataclass


@dataclass
class Book:
    title: str
    pages: int


records = [
    {"title": "Dune", "pages": 412},
    {"title": "Emma", "pages": 474},
]

books = []
for record in records:
    books.append(Book(**record))   # same as Book(title="Dune", pages=412)

for book in books:
    print(book)
