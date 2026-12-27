# WHERE keeps only the rows that match
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE students (name TEXT, marks INTEGER)")
rows = [("Asha", 90), ("Ravi", 75), ("Meera", 82), ("Amit", 80)]
connection.executemany("INSERT INTO students VALUES (?, ?)", rows)

query = "SELECT name, marks FROM students WHERE marks > ?"
for name, marks in connection.execute(query, (80,)):   # one value still needs a comma
    print(f"{name}: {marks}")   # Asha and Meera (80 is not more than 80)

connection.close()
