# GROUP BY collects the rows of each category, SUM adds them up
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE spending (category TEXT, amount INTEGER)")
rows = [("food", 120), ("travel", 60), ("food", 80), ("books", 250), ("travel", 40)]
connection.executemany("INSERT INTO spending VALUES (?, ?)", rows)

query = "SELECT category, SUM(amount) FROM spending GROUP BY category ORDER BY category"
for category, total in connection.execute(query):
    print(f"{category}: Rs {total}")   # books 250, food 200, travel 100

connection.close()
