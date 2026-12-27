# With sqlite3.Row you can write row["city"] instead of row[1]
import sqlite3

connection = sqlite3.connect(":memory:")
connection.row_factory = sqlite3.Row
connection.execute("CREATE TABLE contacts (name TEXT, city TEXT)")
rows = [("Asha", "Kolkata"), ("Ravi", "Pune")]
connection.executemany("INSERT INTO contacts VALUES (?, ?)", rows)

for row in connection.execute("SELECT * FROM contacts"):
    print(f"{row['name']} lives in {row['city']}")

connection.close()
