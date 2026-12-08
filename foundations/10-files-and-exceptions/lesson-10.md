# 📖 Lesson 10 — Files and Exceptions

*Read and write files, and handle errors without crashing your program.*

Works on **Windows**, **macOS**, and **Linux**. You only need a terminal and Python 3.10+.

| Time | Level | You'll build | You'll use |
|:---:|:---:|:---:|:---|
| ~35 min | Beginner | A small file read/write + safe input flow | `open()`, `read()`, `write()`, `with`, `try`/`except` |

---

## 📋 Contents

- [What you need](#-what-you-need)
- [1. Why files and exceptions?](#-1-why-files-and-exceptions)
- [2. Read a file](#-2-read-a-file)
- [3. Paths with pathlib](#-3-paths-with-pathlib)
- [4. Write and append to files](#-4-write-and-append-to-files)
- [5. Exceptions: when things go wrong](#-5-exceptions-when-things-go-wrong)
- [6. Handle specific exceptions](#-6-handle-specific-exceptions)
- [7. else and finally](#-7-else-and-finally)
- [8. Put it together](#-8-put-it-together)
- [9. Read the code](#-9-read-the-code)
- [10. When things break](#-10-when-things-break)
- [11. Try these](#-11-try-these)
- [12. Quick check](#-12-quick-check)

---

## 🧰 What you need

- **Python 3.10 or newer**
- **A terminal** - PowerShell, Command Prompt, Terminal, or any shell
- **A plain-text editor** - VS Code, IDLE, Notepad, or your favorite

> [!TIP]
> Files let your program remember data after it exits. Exceptions let your program respond to problems instead of crashing.

---

## 1. Why files and exceptions?

So far, data lives in variables. When the program ends, the data is gone.

- **Files** store data on disk so you can read it later.
- **Exceptions** are Python's way of signaling an error (missing file, bad number, etc.).

```python
# Data in memory only (gone when program ends)
message = "Hello"
print(message)
```

Output:

```text
Hello
```

In this lesson you'll save text to a file, read it back, and handle common errors safely.

---

## 2. Read a file

Use `open()` to open a file, then read its contents. The `with` keyword closes the file automatically.

```python
from pathlib import Path

# Create a small file to read
Path("hello.txt").write_text("Hello from a file!\nSecond line.\n", encoding="utf-8")

# Read the whole file
with open("hello.txt", "r", encoding="utf-8") as file:
    contents = file.read()

print(contents)
print("Done reading.")
```

Output:

```text
Hello from a file!
Second line.

Done reading.
```

### Read line by line

```python
from pathlib import Path

Path("hello.txt").write_text("Hello from a file!\nSecond line.\n", encoding="utf-8")

with open("hello.txt", "r", encoding="utf-8") as file:
    for line in file:
        print("LINE:", line.rstrip())
```

Output:

```text
LINE: Hello from a file!
LINE: Second line.
```

- `"r"` means read mode.
- `encoding="utf-8"` makes text handling consistent.
- `rstrip()` removes the trailing newline when printing.

> [!NOTE]
> `with` is the recommended way to work with files. It closes the file even if an error happens.

---

## 3. Paths with pathlib

`pathlib.Path` is a clean, cross-platform way to work with file paths.

```python
from pathlib import Path

path = Path("notes.txt")
path.write_text("Line 1\nLine 2\nLine 3\n", encoding="utf-8")

print("Exists:", path.exists())
print("Name:", path.name)
print("Suffix:", path.suffix)

contents = path.read_text(encoding="utf-8")
print("Contents:")
print(contents)
```

Output:

```text
Exists: True
Name: notes.txt
Suffix: .txt
Contents:
Line 1
Line 2
Line 3

```

You can also build paths safely:

```python
from pathlib import Path

folder = Path("data")
file_path = folder / "info.txt"
print(file_path)
```

Output:

```text
data/info.txt
```

On Windows, Python handles the path separator for you when you use `Path`.

---

## 4. Write and append to files

### Write (replace contents)

```python
from pathlib import Path

path = Path("output.txt")
path.write_text("First line\n", encoding="utf-8")
path.write_text("New content\n", encoding="utf-8")  # replaces previous content

print(path.read_text(encoding="utf-8"))
```

Output:

```text
New content

```

### Write with open()

```python
from pathlib import Path

with open("output.txt", "w", encoding="utf-8") as file:
    file.write("Hello\n")
    file.write("World\n")

print(Path("output.txt").read_text(encoding="utf-8"))
```

Output:

```text
Hello
World

```

### Append (add to the end)

```python
from pathlib import Path

path = Path("log.txt")
path.write_text("Start\n", encoding="utf-8")

with open(path, "a", encoding="utf-8") as file:
    file.write("Middle\n")
    file.write("End\n")

print(path.read_text(encoding="utf-8"))
```

Output:

```text
Start
Middle
End

```

| Mode | Meaning |
|:---|:---|
| `"r"` | Read (file must exist) |
| `"w"` | Write (creates or replaces) |
| `"a"` | Append (creates or adds to end) |

> [!WARNING]
> Mode `"w"` replaces the whole file. Use `"a"` if you want to keep existing content.

---

## 5. Exceptions: when things go wrong

An **exception** is an error that happens while the program runs.

```python
# This would crash with ZeroDivisionError:
# print(10 / 0)
print("Program continues only if we handle errors.")
```

Output:

```text
Program continues only if we handle errors.
```

Use `try` and `except` to handle an error:

```python
try:
    result = 10 / 0
    print(result)
except ZeroDivisionError:
    print("You can't divide by zero.")
```

Output:

```text
You can't divide by zero.
```

How it works:

1. Python tries the code in the `try` block.
2. If an error happens, Python jumps to the matching `except` block.
3. The program continues instead of crashing.

---

## 6. Handle specific exceptions

Catch the errors you expect.

### Missing file

```python
from pathlib import Path

path = Path("missing_file_12345.txt")

try:
    contents = path.read_text(encoding="utf-8")
    print(contents)
except FileNotFoundError:
    print("File not found:", path.name)
```

Output:

```text
File not found: missing_file_12345.txt
```

### Bad number conversion

```python
value = "hello"

try:
    number = int(value)
    print(number)
except ValueError:
    print("That is not a valid integer:", value)
```

Output:

```text
That is not a valid integer: hello
```

### Multiple exceptions

```python
values = ["10", "0", "abc"]

for value in values:
    try:
        number = int(value)
        result = 100 / number
        print(value, "->", result)
    except ValueError:
        print(value, "-> not a number")
    except ZeroDivisionError:
        print(value, "-> cannot divide by zero")
```

Output:

```text
10 -> 10.0
0 -> cannot divide by zero
abc -> not a number
```

> [!TIP]
> Handle specific exceptions when you can. It makes bugs easier to understand.

---

## 7. else and finally

`try` can include `else` and `finally`.

- `else` runs if no exception happened.
- `finally` runs no matter what (useful for cleanup/messages).

```python
value = "42"

try:
    number = int(value)
except ValueError:
    print("Invalid number.")
else:
    print("Converted successfully:", number)
finally:
    print("Done checking.")
```

Output:

```text
Converted successfully: 42
Done checking.
```

When an error happens:

```python
value = "abc"

try:
    number = int(value)
except ValueError:
    print("Invalid number.")
else:
    print("Converted successfully:", number)
finally:
    print("Done checking.")
```

Output:

```text
Invalid number.
Done checking.
```

---

## 8. Put it together

This script writes a file, reads it back, and handles a missing file safely. Save it as `notes_manager.py`, then run it.

```python
from pathlib import Path

# Write notes to a file
notes_path = Path("my_notes.txt")
lines = ["Buy milk", "Learn Python files", "Practice exceptions"]
notes_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

# Read the notes back
print("=== My Notes ===")
with open(notes_path, "r", encoding="utf-8") as file:
    for i, line in enumerate(file, start=1):
        print(f"{i}. {line.rstrip()}")

# Safely try to read a file that may not exist
missing_path = Path("missing_notes.txt")
print("\n=== Missing File Check ===")
try:
    text = missing_path.read_text(encoding="utf-8")
except FileNotFoundError:
    print("Could not find:", missing_path.name)
else:
    print(text)
finally:
    print("Finished file check.")
```

Run it:

| System | Command |
|:---|:---|
| Windows | `python notes_manager.py` |
| macOS / Linux | `python3 notes_manager.py` |

Expected output:

```text
=== My Notes ===
1. Buy milk
2. Learn Python files
3. Practice exceptions

=== Missing File Check ===
Could not find: missing_notes.txt
Finished file check.
```

---

## 9. Read the code

| Line or idea | What happens |
|:---|:---|
| `Path("my_notes.txt")` | Creates a path object for a file |
| `write_text(...)` | Writes text to the file (replaces existing content) |
| `with open(..., "r", encoding="utf-8") as file:` | Opens the file for reading and closes it automatically |
| `enumerate(file, start=1)` | Numbers each line as you loop |
| `try:` / `except FileNotFoundError:` | Handles a missing file without crashing |
| `finally:` | Runs cleanup/final message no matter what |

> [!TIP]
> Use `Path` for file paths and existence checks. Use `with open(...)` when you want line-by-line control.

---

## 10. When things break

| Problem | What it usually means | What to do |
|:---|:---|:---|
| `FileNotFoundError` | Path is wrong or file doesn't exist | Check the filename/path; handle with `try/except` |
| `PermissionError` | You don't have access to that location | Write to a folder you own (like your project folder) |
| Garbled text / weird characters | Encoding mismatch | Use `encoding="utf-8"` when reading and writing |
| File got overwritten | Used `"w"` mode | Use `"a"` to append |
| `ValueError` from `int()` | Input/text was not a number | Validate or catch `ValueError` |
| Program crashes on bad input/file | No exception handling | Wrap risky code in `try/except` |

Example of a safe pattern:

```python
from pathlib import Path

path = Path("config.txt")
try:
    text = path.read_text(encoding="utf-8")
except FileNotFoundError:
    text = "default config"
    path.write_text(text, encoding="utf-8")

print(text)
```

Output:

```text
default config
```

---

## 11. Try these

Do these in a scratch file.

1. Write three lines to a file named `practice.txt`, then read and print it.
2. Append one more line to `practice.txt`.
3. Ask the user for a filename and print a friendly message if it does not exist.
4. Write a program that converts input to `int()` and catches `ValueError`.
5. Loop over `["10", "0", "x"]` and handle both `ValueError` and `ZeroDivisionError`.

---

## 12. Quick check

<details>
<summary>Show answers</summary>

1. Use `Path("practice.txt").write_text(...)` or `open(..., "w")`, then read it back.
2. Open with mode `"a"` and call `file.write(...)`.
3. Wrap `read_text()` (or `open()`) in `try/except FileNotFoundError`.
4. Put `int(...)` inside `try` and catch `ValueError`.
5. Use two `except` blocks: one for `ValueError`, one for `ZeroDivisionError`.

</details>

### You learned

- How to read and write text files
- How to use `pathlib.Path` for cross-platform paths
- The difference between write (`"w"`) and append (`"a"`)
- How to handle exceptions with `try`/`except`
- How `else` and `finally` behave

**Next up:** Lesson 11 - Testing.

---

> [!TIP]
> When working with files, print the path you're using. Most "file not found" bugs are just the wrong path.
