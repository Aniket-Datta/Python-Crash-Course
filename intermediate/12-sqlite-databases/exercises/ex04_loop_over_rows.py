# Each row is a tuple, so we can unpack it in the for loop
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE students (name TEXT, marks INTEGER)")
rows = [("Asha", 90), ("Ravi", 75), ("Meera", 82)]
connection.executemany("INSERT INTO students VALUES (?, ?)", rows)

for name, marks in connection.execute("SELECT name, marks FROM students"):
    print(f"{name} scored {marks}")

connection.close()
