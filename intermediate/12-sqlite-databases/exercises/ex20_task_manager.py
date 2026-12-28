# A tiny task manager: add, finish and list tasks in one table
import sqlite3


def add_task(connection, title):
    connection.execute("INSERT INTO tasks (title, done) VALUES (?, 0)", (title,))


def finish_task(connection, task_id):
    result = connection.execute("UPDATE tasks SET done = 1 WHERE id = ?", (task_id,))
    if result.rowcount == 0:
        print(f"There is no task {task_id}")


def list_tasks(connection):
    for task_id, title, done in connection.execute("SELECT id, title, done FROM tasks"):
        mark = "x" if done else " "
        print(f"[{mark}] {task_id}. {title}")


connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT, done INTEGER)")

for title in ["Read lesson 12", "Write some SQL", "Take a break"]:
    add_task(connection, title)

finish_task(connection, 1)
finish_task(connection, 9)   # There is no task 9
list_tasks(connection)       # only task 1 has an x

connection.close()
