# ORDER BY sorts the rows; DESC means from high to low
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE students (name TEXT, marks INTEGER)")
rows = [("Ravi", 75), ("Asha", 90), ("Amit", 62), ("Meera", 82)]
connection.executemany("INSERT INTO students VALUES (?, ?)", rows)

query = "SELECT name, marks FROM students ORDER BY marks DESC"
for name, marks in connection.execute(query):
    print(f"{marks} {name}")   # 90 Asha comes first

connection.close()
