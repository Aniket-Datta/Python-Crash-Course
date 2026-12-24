# 📊 Module 08 — CSV Files

*Read and write table data that spreadsheets can open.*

Works on **Windows**, **macOS**, and **Linux**. You only need Python 3.10+.

| Time | Level | You'll learn | You'll use |
|:---:|:---:|:---|:---|
| ~30 min | Intermediate | Reading and writing table data | `csv.reader`, `csv.writer`, `DictReader`, `DictWriter` |

---

## 1. What is a CSV file?

CSV means **comma-separated values**: one row per line, usually with a header first.

```text
name,marks
Asha,90
Ravi,75
```

## 2. Read rows

`csv.reader` gives each row as a list of strings. `io.StringIO` makes a string
act like an open file, so you can practise without creating one:

```python
import csv
import io

data = io.StringIO("name,marks\nAsha,90\nRavi,75\n")
reader = csv.reader(data)
header = next(reader)     # take the first row
print(header)             # ['name', 'marks']

for row in reader:
    print(row[0], int(row[1]))   # values are text, so convert numbers
```

## 3. Write and read a real file

Always open CSV files with `newline=""`, so no blank lines appear on Windows:

```python
import csv
from pathlib import Path

path = Path("marks.csv")

with open(path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "marks"])                 # one row
    writer.writerows([["Asha", 90], ["Ravi", 75]])     # many rows

with open(path, newline="", encoding="utf-8") as file:
    for row in csv.reader(file):
        print(row)

path.unlink()   # delete the practice file
```

Mode `"a"` adds rows to the end instead of replacing the file.

## 4. Rows as dictionaries

`DictReader` uses the header as keys:

```python
import csv
import io

data = io.StringIO("name,marks\nAsha,90\nRavi,75\n")
for row in csv.DictReader(data):
    print(row["name"], row["marks"])
```

`DictWriter` needs the column names in `fieldnames`:

```python
import csv
import io

output = io.StringIO()
writer = csv.DictWriter(output, fieldnames=["name", "marks"])
writer.writeheader()
writer.writerow({"name": "Asha", "marks": 90})
print(output.getvalue())   # everything written so far
```

## 5. Commas inside a value

Quotes protect a comma, and the `csv` module handles them for you.
`text.split(",")` would cut the value in two:

```python
import csv
import io

data = io.StringIO('name,city\nAsha,"Kolkata, India"\n')
for row in csv.reader(data):
    print(row)   # the second row is ['Asha', 'Kolkata, India']
```

For another separator, pass `delimiter`, e.g. `csv.reader(data, delimiter=";")`.

---

## 🎯 Try these

1. Read a small CSV and print each row.
2. Skip the header and add up a number column.
3. Read the same data with `DictReader`.
4. Write two rows to a file, read them back, then delete the file.

## ✅ Quick check

- `reader` gives lists, `DictReader` gives dictionaries.
- Every value is read as text; use `int()` or `float()` for numbers.
- Open real files with `newline=""`.
