# A file name instead of ":memory:" keeps the data after closing
import sqlite3
from pathlib import Path

path = Path("practice_school.db")
path.unlink(missing_ok=True)   # start fresh if an old copy is there

connection = sqlite3.connect(path)
connection.execute("CREATE TABLE students (name TEXT, marks INTEGER)")
connection.execute("INSERT INTO students VALUES (?, ?)", ("Asha", 90))
connection.commit()            # without this the row is not saved
connection.close()
print("Saved and closed")

connection = sqlite3.connect(path)   # open the same file again
print("Read back:", connection.execute("SELECT * FROM students").fetchall())
connection.close()

path.unlink()                  # delete the practice file
print("File still there?", path.exists())   # False
