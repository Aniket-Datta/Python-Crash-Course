# 🚦 Lesson 05 — Conditionals: Making Decisions

*Teach your program to choose what to do next.*

Works on **Windows**, **macOS**, and **Linux**. You only need a terminal and Python 3.10+.

| ⏱️ Time | 🧠 Level | 🎯 You'll build | 🧰 You'll use |
|:---:|:---:|:---:|:---|
| ~25 min | Beginner | A simple access checker | Comparisons, `if`, `elif`, `else`, `and`/`or`/`not` |

---

## 📋 Contents

- [What you need](#-what-you-need)
- [1. True or false decisions](#-1-true-or-false-decisions)
- [2. The if statement](#-2-the-if-statement)
- [3. if and else](#-3-if-and-else)
- [4. Many choices with elif](#-4-many-choices-with-elif)
- [5. Combine conditions](#-5-combine-conditions)
- [6. Check values in lists](#-6-check-values-in-lists)
- [7. Put it together](#-7-put-it-together)
- [8. Read the code](#-8-read-the-code)
- [9. When things break](#-9-when-things-break)
- [10. Try these](#-10-try-these)
- [11. Quick check](#-11-quick-check)

---

## 🧰 What you need

- **Python 3.10 or newer**
- **A terminal** — PowerShell, Command Prompt, Terminal, or any shell
- **A plain-text editor** — VS Code, IDLE, Notepad, or your favorite

> [!TIP]
> Conditionals are about asking a question. If the answer is `True`, Python runs the indented block.

---

## ✅ 1. True or false decisions

A **condition** is an expression that becomes `True` or `False`.

```python
age = 18
print(age >= 18)
print(age < 18)
```

Output:

```text
True
False
```

Common comparison operators:

| Operator | Meaning | Example | Result |
|:---:|:---|:---|:---:|
| `==` | equal to | `5 == 5` | `True` |
| `!=` | not equal to | `5 != 3` | `True` |
| `>` | greater than | `7 > 3` | `True` |
| `<` | less than | `7 < 3` | `False` |
| `>=` | greater than or equal to | `5 >= 5` | `True` |
| `<=` | less than or equal to | `4 <= 3` | `False` |

> [!NOTE]
> Use `==` to compare values. A single `=` assigns a value to a variable.

---

## 🚪 2. The if statement

An `if` statement runs code only when the condition is `True`.

```python
temperature = 35

if temperature > 30:
    print("It is hot outside.")
    print("Drink some water.")
```

Output:

```text
It is hot outside.
Drink some water.
```

If the condition is `False`, Python skips the indented block:

```python
temperature = 20

if temperature > 30:
    print("It is hot outside.")

print("Check complete.")
```

Output:

```text
Check complete.
```

> [!WARNING]
> The colon `:` at the end of the `if` line is required. The next lines must be indented.

---

## 🔀 3. if and else

Use `else` for the “otherwise” case.

```python
age = 16

if age >= 18:
    print("You can vote.")
else:
    print("You are not old enough to vote yet.")
```

Output:

```text
You are not old enough to vote yet.
```

Only one branch runs:

```python
number = 10

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")
```

Output:

```text
Even number
```

---

## 🪜 4. Many choices with elif

Use `elif` (short for “else if”) when there are several possible paths.

```python
score = 82

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "Needs practice"

print("Grade:", grade)
```

Output:

```text
Grade: B
```

Python checks conditions from top to bottom and runs the **first** one that is `True`.

```python
light = "yellow"

if light == "green":
    print("Go")
elif light == "yellow":
    print("Slow down")
elif light == "red":
    print("Stop")
else:
    print("Unknown signal")
```

Output:

```text
Slow down
```

> [!TIP]
> Put the most specific or highest-priority condition first.

---

## 🔗 5. Combine conditions

Sometimes one test is not enough. Use `and`, `or`, and `not`.

### `and` — both must be true

```python
age = 20
has_id = True

if age >= 18 and has_id:
    print("Entry allowed")
else:
    print("Entry not allowed")
```

Output:

```text
Entry allowed
```

### `or` — at least one must be true

```python
day = "Saturday"

if day == "Saturday" or day == "Sunday":
    print("It is the weekend")
else:
    print("It is a weekday")
```

Output:

```text
It is the weekend
```

### `not` — flips the result

```python
is_raining = False

if not is_raining:
    print("You can go for a walk")
```

Output:

```text
You can go for a walk
```

| Expression | Result |
|:---|:---:|
| `True and True` | `True` |
| `True and False` | `False` |
| `True or False` | `True` |
| `False or False` | `False` |
| `not True` | `False` |
| `not False` | `True` |

---

## 📦 6. Check values in lists

You can use conditionals with lists. The `in` keyword checks whether a value is present.

```python
allowed_users = ["ada", "ben", "chloe"]
user = "ben"

if user in allowed_users:
    print("Welcome back!")
else:
    print("Access denied.")
```

Output:

```text
Welcome back!
```

You can also check for a missing value:

```python
banned_users = ["spam_bot", "fake_account"]
user = "maria"

if user not in banned_users:
    print("User is allowed to comment.")
```

Output:

```text
User is allowed to comment.
```

An empty list is treated as `False` in a condition:

```python
items = []

if items:
    print("The list has items.")
else:
    print("The list is empty.")
```

Output:

```text
The list is empty.
```

---

## 🧪 7. Put it together

This script checks a visitor's access level. Save it as `access_check.py`, then run it.

```python
# A simple access checker
name = "Asha"
age = 20
has_ticket = True
role = "member"
banned_users = ["spam_bot", "fake_account"]

print(f"Checking access for {name}...")

if name.lower() in banned_users:
    print("Access denied: banned user.")
elif age < 18:
    print("Access denied: must be 18 or older.")
elif not has_ticket:
    print("Access denied: ticket required.")
else:
    print("Access granted.")

    if role == "admin":
        print("Role: full access")
    elif role == "member":
        print("Role: standard access")
    else:
        print("Role: guest access")

print("Check complete.")
```

Run it:

| System | Command |
|:---|:---|
| Windows | `python access_check.py` |
| macOS / Linux | `python3 access_check.py` |

Expected output:

```text
Checking access for Asha...
Access granted.
Role: standard access
Check complete.
```

---

## 🔎 8. Read the code

| Line or idea | What happens |
|:---|:---|
| `if name.lower() in banned_users:` | Checks the name against a blocked list |
| `elif age < 18:` | Runs only if the first condition was `False` |
| `elif not has_ticket:` | Blocks access when ticket is missing |
| `else:` | Handles the case where all checks passed |
| Nested `if` inside `else` | Makes a second decision after access is granted |
| `print("Check complete.")` | Runs once at the end, outside the `if`/`elif`/`else` block |

> [!TIP]
> Indentation shows structure. The nested `role` check runs only when access is granted.

---

## 🚑 9. When things break

| Problem | What it usually means | What to do |
|:---|:---|:---|
| `SyntaxError: invalid syntax` near `if` | Missing colon `:` | Add `:` at the end of `if`, `elif`, or `else` |
| `IndentationError` | Block not indented correctly | Indent code inside the condition by 4 spaces |
| Wrong branch runs | Comparison uses `=` instead of `==` | Use `==` for comparison |
| Condition never matches text | Case or spelling differs | Compare carefully; use `.lower()` when helpful |
| `NameError` | Variable name misspelled | Check the variable name |

Example of a fix:

```python
age = 20

# Problem:
# if age = 18:
#     print("Exactly 18")

# Fix:
if age == 18:
    print("Exactly 18")
else:
    print("Not 18")
```

Output:

```text
Not 18
```

---

## 🧪 10. Try these

Do these in a scratch file.

1. Store a number and print whether it is positive, negative, or zero.
2. Store a password in a variable. Print `"Access granted"` only when it equals `"python123"`.
3. Store an age and a boolean like `has_permission = True`. Print whether the person can enter.
4. Make a list of fruits and check whether `"mango"` is in the list.
5. Store a score from 0 to 100 and print `A`, `B`, `C`, or `Needs practice` using `if`/`elif`/`else`.

---

## ✅ 11. Quick check

<details>
<summary>Show answers</summary>

1. Use `if number > 0:`, `elif number < 0:`, and `else:` for zero.
2. `if password == "python123": print("Access granted")`
3. Use `and`: `if age >= 18 and has_permission: ...`
4. `if "mango" in fruits: print("Found")`
5. Check from highest to lowest: `>= 90`, `>= 80`, `>= 70`, then `else`.

</details>

### You learned

- How comparisons produce `True` or `False`
- How to use `if`, `else`, and `elif`
- How to combine conditions with `and`, `or`, and `not`
- How to check list membership with `in`
- How to read and debug basic conditional blocks

**Next up:** Lesson 06 — Dictionaries: key-value data.

---

> [!TIP]
> If a condition confuses you, print it first. Seeing `True` or `False` makes the decision easy to understand.
