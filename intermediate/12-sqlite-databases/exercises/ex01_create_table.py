# ":memory:" makes a practice database that leaves no file behind
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE students (name TEXT, marks INTEGER)")
connection.execute("INSERT INTO students VALUES (?, ?)", ("Asha", 90))

row = connection.execute("SELECT * FROM students").fetchone()   # * means every column
print(row)   # ('Asha', 90)

connection.close()
