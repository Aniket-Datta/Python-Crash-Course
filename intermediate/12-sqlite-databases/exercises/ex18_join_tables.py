# JOIN connects each book to its author using the author's id
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE authors (id INTEGER PRIMARY KEY, name TEXT)")
connection.execute("CREATE TABLE books (title TEXT, author_id INTEGER)")

authors = [(1, "Jane Austen"), (2, "George Orwell")]
connection.executemany("INSERT INTO authors VALUES (?, ?)", authors)

books = [("Emma", 1), ("Animal Farm", 2), ("Persuasion", 1)]
connection.executemany("INSERT INTO books VALUES (?, ?)", books)

query = """SELECT books.title, authors.name
FROM books JOIN authors ON books.author_id = authors.id
ORDER BY books.title"""

for title, author in connection.execute(query):
    print(f"{title} by {author}")

connection.close()
