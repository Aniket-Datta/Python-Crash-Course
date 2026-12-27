# If an error happens inside "with connection:", the whole block is undone
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE accounts (name TEXT, money INTEGER)")
with connection:
    connection.execute("INSERT INTO accounts VALUES (?, ?)", ("Asha", 100))

print("Before:", connection.execute("SELECT * FROM accounts").fetchall())

try:
    with connection:
        connection.execute("UPDATE accounts SET money = 40 WHERE name = ?", ("Asha",))
        connection.execute("INSERT INTO accounts VALUES (?, ?)", ("Ravi", 60))
        print("Inside:", connection.execute("SELECT * FROM accounts").fetchall())
        raise ValueError("The payment failed")   # pretend something went wrong
except ValueError as error:
    print("Error: ", error)

print("After: ", connection.execute("SELECT * FROM accounts").fetchall())   # both undone

connection.close()
