# Each ? is filled in from the tuple, in the same order
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE books (title TEXT, pages INTEGER)")

command = "INSERT INTO books VALUES (?, ?)"
connection.execute(command, ("Dune", 412))

# These values could come from the user:
# title = input("Title: ")
# pages = int(input("Pages: "))
title = "Emma"
pages = 474
connection.execute(command, (title, pages))   # safe, unlike an f-string

print(connection.execute("SELECT * FROM books").fetchall())
connection.close()
