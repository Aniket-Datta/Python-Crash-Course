# We only give the title; INTEGER PRIMARY KEY fills in the id
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT)")

for title in ["Read", "Code", "Sleep"]:
    connection.execute("INSERT INTO tasks (title) VALUES (?)", (title,))

for task_id, title in connection.execute("SELECT id, title FROM tasks"):
    print(f"{task_id}. {title}")   # 1. Read, 2. Code, 3. Sleep

connection.close()
