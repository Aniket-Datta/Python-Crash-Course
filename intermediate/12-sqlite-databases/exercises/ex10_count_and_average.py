# COUNT and AVG do the maths inside the database
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE students (name TEXT, marks INTEGER)")
rows = [("Asha", 90), ("Ravi", 75), ("Meera", 82)]
connection.executemany("INSERT INTO students VALUES (?, ?)", rows)

query = "SELECT COUNT(*), AVG(marks) FROM students"
count, average = connection.execute(query).fetchone()   # the answer is one row

print("Students:", count)              # 3
print(f"Average: {average:.2f}")       # 82.33

connection.close()
