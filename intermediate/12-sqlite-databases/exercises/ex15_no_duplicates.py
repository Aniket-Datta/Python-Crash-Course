# UNIQUE makes the database refuse a repeated value
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE users (email TEXT UNIQUE)")

for email in ["asha@example.com", "ravi@example.com", "asha@example.com"]:
    try:
        connection.execute("INSERT INTO users VALUES (?)", (email,))
        print("Added:", email)
    except sqlite3.IntegrityError:
        print("Already used:", email)

connection.close()
