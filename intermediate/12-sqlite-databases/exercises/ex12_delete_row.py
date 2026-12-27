# rowcount tells you how many rows were deleted
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE fruits (name TEXT)")
connection.executemany("INSERT INTO fruits VALUES (?)", [("apple",), ("mango",), ("kiwi",)])

result = connection.execute("DELETE FROM fruits WHERE name = ?", ("mango",))
print("Deleted:", result.rowcount)   # Deleted: 1

print("Left:", connection.execute("SELECT name FROM fruits").fetchall())

connection.close()
