# executemany runs the same INSERT once for every tuple in the list
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE cities (name TEXT, country TEXT)")

cities = [("Delhi", "India"), ("Tokyo", "Japan"), ("Paris", "France")]
connection.executemany("INSERT INTO cities VALUES (?, ?)", cities)

rows = connection.execute("SELECT * FROM cities").fetchall()
print(len(rows), "rows added")   # 3 rows added
for row in rows:
    print(row)

connection.close()
