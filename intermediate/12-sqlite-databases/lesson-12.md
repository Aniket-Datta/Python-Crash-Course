# 🗄 Module 12 — SQLite Databases

*Store data in tables and ask questions about it with SQL.*

Works on **Windows**, **macOS**, and **Linux**. You only need Python 3.10+.

| Time | Level | You'll learn | You'll use |
|:---:|:---:|:---|:---|
| ~40 min | Intermediate | Saving and querying table data | `sqlite3`, `CREATE TABLE`, `INSERT`, `SELECT`, `UPDATE`, `DELETE` |

---

## 1. Connect and create a table

A database holds **tables** made of rows and columns. SQLite comes with Python.
The special name `":memory:"` makes a practice database that leaves no file behind:

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE students (name TEXT, marks INTEGER)")
print("Table ready")
connection.close()
```

Common column types are `TEXT`, `INTEGER` and `REAL` (decimal numbers).

## 2. Add rows and read them back

Put a `?` for each value and pass the values separately. **Never** build SQL with
an f-string: text typed by a user could then change your command.

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE students (name TEXT, marks INTEGER)")

connection.execute("INSERT INTO students VALUES (?, ?)", ("Asha", 90))
rows = [("Ravi", 75), ("Meera", 82)]
connection.executemany("INSERT INTO students VALUES (?, ?)", rows)
connection.commit()   # save the changes

for row in connection.execute("SELECT name, marks FROM students"):
    print(row)        # each row is a tuple, e.g. ('Asha', 90)
connection.close()
```

## 3. Filter, sort and limit

The next examples share this small table:

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE students (name TEXT, marks INTEGER)")
rows = [("Asha", 90), ("Ravi", 75), ("Meera", 82)]
connection.executemany("INSERT INTO students VALUES (?, ?)", rows)

query = "SELECT name FROM students WHERE marks > ? ORDER BY marks DESC"
print(connection.execute(query, (80,)).fetchall())   # [('Asha',), ('Meera',)]

query = "SELECT name FROM students ORDER BY marks LIMIT 1"
print(connection.execute(query).fetchone())          # ('Ravi',)

query = "SELECT name FROM students WHERE name LIKE ?"
print(connection.execute(query, ("A%",)).fetchall())   # [('Asha',)]

query = "SELECT COUNT(*), AVG(marks), MAX(marks) FROM students"
print(connection.execute(query).fetchone())            # (3, 82.33333333333333, 90)
connection.close()
```

- `fetchone()` gives one row, or `None` if there is none. `fetchall()` gives a list.
- One value still needs a tuple: `(80,)` with the comma.
- In `LIKE`, `%` means "any text here".

## 4. Change and delete rows

Always add `WHERE`, or **every** row is changed:

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT, done INTEGER)")
connection.execute("INSERT INTO tasks (title, done) VALUES (?, ?)", ("Read", 0))
connection.execute("INSERT INTO tasks (title, done) VALUES (?, ?)", ("Code", 0))

connection.execute("UPDATE tasks SET done = 1 WHERE title = ?", ("Read",))
result = connection.execute("DELETE FROM tasks WHERE title = ?", ("Code",))
print(result.rowcount, "row deleted")                           # 1 row deleted
print(connection.execute("SELECT * FROM tasks").fetchall())     # [(1, 'Read', 1)]
connection.close()
```

`id INTEGER PRIMARY KEY` gives each row its own number automatically.

## 5. Group rows and join tables

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE authors (id INTEGER PRIMARY KEY, name TEXT)")
connection.execute("CREATE TABLE books (title TEXT, author_id INTEGER)")
connection.executemany("INSERT INTO authors VALUES (?, ?)", [(1, "Austen"), (2, "Stoker")])
books = [("Emma", 1), ("Persuasion", 1), ("Dracula", 2)]
connection.executemany("INSERT INTO books VALUES (?, ?)", books)

query = "SELECT author_id, COUNT(*) FROM books GROUP BY author_id"
print(connection.execute(query).fetchall())   # [(1, 2), (2, 1)]

query = """SELECT books.title, authors.name
FROM books JOIN authors ON books.author_id = authors.id
ORDER BY books.title"""
for title, author in connection.execute(query):
    print(title, "by", author)
connection.close()
```

## 6. Columns by name, and undoing changes

`sqlite3.Row` lets you read columns by name. `with connection:` commits if all
goes well and undoes everything in the block if an error happens:

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.row_factory = sqlite3.Row
connection.execute("CREATE TABLE users (name TEXT UNIQUE)")   # no repeated names

with connection:
    connection.execute("INSERT INTO users VALUES (?)", ("Asha",))

try:
    with connection:
        connection.execute("INSERT INTO users VALUES (?)", ("Ravi",))
        connection.execute("INSERT INTO users VALUES (?)", ("Asha",))
except sqlite3.IntegrityError:
    print("That name is taken")

for row in connection.execute("SELECT name FROM users"):
    print(row["name"])   # only Asha - Ravi was undone
connection.close()
```

To keep the data, connect to a file name such as `"school.db"` instead of `":memory:"`.

---

## 🎯 Try these

1. Create a table of books and add two rows.
2. Print only the books with more than 300 pages.
3. Update one row, then print the table again.
4. Count the rows with `COUNT(*)`.

## ✅ Quick check

- Use `?` for values, never an f-string.
- `commit()` saves changes; `close()` ends the connection.
- `WHERE` picks rows, `ORDER BY` sorts, `GROUP BY` collects them.
- Without `WHERE`, `UPDATE` and `DELETE` touch every row.
