# In LIKE, % means "any text here", so "A%" is anything starting with A
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE students (name TEXT)")
rows = [("Asha",), ("Ravi",), ("Amit",), ("Meera",)]
connection.executemany("INSERT INTO students VALUES (?)", rows)

query = "SELECT name FROM students WHERE name LIKE ?"
for row in connection.execute(query, ("A%",)):
    print(row[0])   # Asha and Amit

connection.close()
