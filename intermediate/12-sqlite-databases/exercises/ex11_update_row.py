# UPDATE changes rows; WHERE makes sure only Ravi is changed
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE students (name TEXT, marks INTEGER)")
rows = [("Asha", 90), ("Ravi", 75)]
connection.executemany("INSERT INTO students VALUES (?, ?)", rows)

print("Before:", connection.execute("SELECT * FROM students").fetchall())

connection.execute("UPDATE students SET marks = ? WHERE name = ?", (85, "Ravi"))

print("After: ", connection.execute("SELECT * FROM students").fetchall())

connection.close()
