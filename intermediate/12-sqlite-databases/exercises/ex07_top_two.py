# Sort from high to low, then LIMIT 2 keeps only the first 2 rows
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE students (name TEXT, marks INTEGER)")
rows = [("Ravi", 75), ("Asha", 90), ("Amit", 62), ("Meera", 82)]
connection.executemany("INSERT INTO students VALUES (?, ?)", rows)

query = "SELECT name, marks FROM students ORDER BY marks DESC LIMIT 2"
place = 1
for name, marks in connection.execute(query):
    print(f"{place}. {name} ({marks})")
    place += 1

connection.close()
