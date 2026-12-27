# fetchone gives one row, or None when nothing matches
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE contacts (name TEXT, city TEXT)")
rows = [("Asha", "Kolkata"), ("Ravi", "Pune")]
connection.executemany("INSERT INTO contacts VALUES (?, ?)", rows)

query = "SELECT city FROM contacts WHERE name = ?"
for name in ["Ravi", "John"]:
    row = connection.execute(query, (name,)).fetchone()
    if row:
        print(f"{name} lives in {row[0]}")
    else:
        print(f"{name} was not found")

connection.close()
