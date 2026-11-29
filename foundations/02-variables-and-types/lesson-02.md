# 🧩 Lesson 02 — Variables and Types

*Give values a name, change text, do math, and print results that read like a sentence.*

Works on **Windows**, **macOS**, and **Linux**. You only need a terminal and Python 3.10+.

| ⏱️ Time | 🧠 Level | 🎯 You'll build | 🧰 You'll use |
|:---:|:---:|:---:|:---|
| ~20 min | Beginner | A tiny profile printer | Names, strings, numbers, booleans, f-strings |

---

## 📋 Contents

- [What you need](#-what-you-need)
- [1. Names for values](#-1-names-for-values)
- [2. Text and strings](#-2-text-and-strings)
- [3. Numbers](#-3-numbers)
- [4. True or false](#-4-true-or-false)
- [5. Put it together](#-5-put-it-together)
- [6. Read the code](#-6-read-the-code)
- [7. When things break](#-7-when-things-break)
- [8. Try these](#-8-try-these)
- [9. Quick check](#-9-quick-check)

---

## 🧰 What you need

- **Python 3.10 or newer**
- **A terminal** — PowerShell, Command Prompt, Terminal, or any shell
- **A plain-text editor** — VS Code, IDLE, Notepad, or your favorite

> [!TIP]
> You do not need to memorize anything yet. Type the examples, run them, then change one thing and run them again.

---

## 🏷 1. Names for values

A **variable** is a name that points at a value. You create it with `=`.

```python
name = "Ada"
level = 3
```

Read `name = "Ada"` as: “keep the text `Ada` under the name `name`.”

### Naming rules

| Rule | Good | Not good |
|:---|:---|:---|
| Start with a letter or `_` | `age`, `_score` | `2age` |
| Use letters, digits, `_` only | `user_name2` | `user-name` |
| Case matters | `Total` and `total` differ | — |
| Do not use Python keywords | `count` | `class` |
| Prefer clear, lowercase names | `first_name` | `fn` |

> [!NOTE]
> The common style for multi-word variable names is `snake_case`: lowercase words joined by underscores.

### Change a value later

```python
score = 10
print(score)

score = 12
print(score)
```

Output:

```text
10
12
```

The name stayed the same; the value it points at changed.

---

## 🔤 2. Text and strings

Text values are called **strings**. You can wrap them in single or double quotes.

```python
first = "Ada"
last = 'Lovelace'
```

Both are valid. Pick one style and stay consistent in a file.

### Useful string methods

A **method** is an action you ask a value to perform. Write it as `value.method()`.

```python
name = "  ada lovelace  "

print(name.title())
print(name.upper())
print(name.lower())
print(name.strip())
```

Output:

```text
  Ada Lovelace  
  ADA LOVELACE  
  ada lovelace  
ada lovelace
```

| Method | What it does | Example result |
|:---|:---|:---|
| `.title()` | Capitalizes each word | `"Ada Lovelace"` |
| `.upper()` | Makes all letters uppercase | `"ADA LOVELACE"` |
| `.lower()` | Makes all letters lowercase | `"ada lovelace"` |
| `.strip()` | Removes outer whitespace | `"ada lovelace"` |

> [!WARNING]
> These methods return a **new** string. They do not change the original unless you assign the result:
>
> ```python
> name = name.strip()
> ```

### Join text with `+`

```python
first = "Ada"
last = "Lovelace"

full = first + " " + last
print(full)
```

Output:

```text
Ada Lovelace
```

The `+` operator joins strings. Add your own space, or the words will touch.

### Tabs and newlines

Special escape sequences let you shape plain text:

```python
print("Name:\tAda")
print("Line one\nLine two")
```

Output:

```text
Name:	Ada
Line one
Line two
```

| Escape | Meaning |
|:---:|:---|
| `\t` | Tab |
| `\n` | New line |

> [!NOTE]
> Tabs can look different in different editors. For visible alignment in printed output, spaces are often easier to predict.

### Quotes inside quotes

Use the other quote type, or escape a quote with `\`.

```python
print("She said, 'Hello!'")
print('She said, "Hello!"')
print("She said, \"Hello!\"")
```

All three print the same words; only the quote marks around `Hello!` look different.

### Format with f-strings

An **f-string** puts values right inside a text string. Start with `f` and wrap expressions in `{}`.

```python
name = "Ada"
level = 3

print(f"Player: {name}")
print(f"Next level: {level + 1}")
print(f"Neat name: {name.lower()}")
```

Output:

```text
Player: Ada
Next level: 4
Neat name: ada
```

Anything inside `{}` is evaluated as Python code. This is usually clearer than long `+` chains.

---

## 🔢 3. Numbers

Python has two common number types for daily work:

| Type | Meaning | Examples |
|:---|:---|:---|
| `int` | Whole number | `3`, `-7`, `1000` |
| `float` | Number with a decimal point | `12.5`, `0.0`, `-3.25` |

```python
level = 3        # int
points = 12.5    # float

print(type(level).__name__)
print(type(points).__name__)
```

Output:

```text
int
float
```

### Arithmetic

```python
a = 10
b = 3

print(a + b)   # addition
print(a - b)   # subtraction
print(a * b)   # multiplication
print(a / b)   # division
print(a // b)  # floor division
print(a % b)   # remainder
print(a ** b)  # power
```

Output:

```text
13
7
30
3.3333333333333335
3
1
1000
```

| Operator | Meaning |
|:---:|:---|
| `+` | Add |
| `-` | Subtract |
| `*` | Multiply |
| `/` | Divide; result is a float |
| `//` | Floor divide; round down to a whole number |
| `%` | Remainder |
| `**` | Exponent |

> [!TIP]
> Large numbers can include underscores for readability. Python ignores them:
>
> ```python
> population = 1_250_000
> print(population)  # 1250000
> ```

### Convert text to numbers

Input often arrives as text. Convert it before doing math.

```python
age_text = "20"
age = int(age_text)
print(age + 1)

price_text = "4.50"
price = float(price_text)
print(price * 2)
```

Output:

```text
21
9.0
```

| Function | Turns | Into |
|:---|:---|:---|
| `int("20")` | Text | Whole number |
| `float("4.50")` | Text | Decimal number |
| `str(20)` | Number | Text |

> [!WARNING]
> `int("4.50")` fails because `int()` cannot read a decimal string. Use `float("4.50")` for decimals.

---

## ✅ 4. True or false

A **boolean** has only two values: `True` or `False`. Notice the capital letters.

```python
is_ready = True
has_license = False

print(is_ready)
print(type(is_ready).__name__)
```

Output:

```text
True
bool
```

Comparisons produce booleans:

```python
level = 3

print(level > 2)
print(level == 4)
```

Output:

```text
True
False
```

| Operator | Meaning |
|:---:|:---|
| `>` | Greater than |
| `<` | Less than |
| `>=` | Greater than or equal |
| `<=` | Less than or equal |
| `==` | Equal to |
| `!=` | Not equal to |

> [!NOTE]
> `=` assigns a value. `==` compares two values. Mixing them up is a very common beginner mistake.

---

## 🧩 5. Put it together

Save this as a `.py` file and run it. Every piece comes from this lesson.

```python
# A tiny profile printer
first_name = "Ada"
last_name = "Lovelace"
nickname = "  ada  "
level = 3
points = 12.5
is_active = True

full_name = first_name + " " + last_name
clean_nickname = nickname.strip()

print(full_name.title())
print(clean_nickname.upper())
print(f"Player: {full_name}")
print(f"Level {level}, points {points}")
print(f"Next level: {level + 1}")
print(f"Double points: {points * 2}")
print(f"Active: {is_active}")
print(f"Types: {type(level).__name__}, {type(points).__name__}, {type(is_active).__name__}")
```

Expected output:

```text
Ada Lovelace
ADA
Player: Ada Lovelace
Level 3, points 12.5
Next level: 4
Double points: 25.0
Active: True
Types: int, float, bool
```

---

## 🔎 6. Read the code

| Line or expression | What happens |
|:---|:---|
| `first_name = "Ada"` | Stores text under the name `first_name` |
| `full_name = first_name + " " + last_name` | Joins two strings with a space between |
| `nickname.strip()` | Returns `ada` without the outside spaces |
| `.title()` | Displays `Ada Lovelace` |
| `.upper()` | Displays `ADA` |
| `f"Player: {full_name}"` | Inserts the variable into a sentence |
| `level + 1` | Calculates `4` |
| `points * 2` | Calculates `25.0` |
| `type(...).__name__` | Shows the type name as readable text |

> [!TIP]
> Change the values at the top of the script and run it again. You will see how the rest of the program follows those names.

---

## 🛠 7. When things break

| Message | Usual cause | Fix |
|:---|:---|:---|
| `NameError: name 'fist_name' is not defined` | Spelling mistake or use before assignment | Check the name and the order of lines |
| `TypeError: can only concatenate str (not "int") to str` | Joining text with a number using `+` | Use an f-string or `str(number)` |
| `SyntaxError: unterminated string literal` | Missing matching quote | Close the string with the same quote type |
| `ValueError: invalid literal for int() with base 10: '12.5'` | Used `int()` on a decimal string | Use `float()` instead |
| `TypeError: 'bool' object is not subscriptable` | Used `[]` on a boolean | Check whether you meant a string or list |

Example of a fix:

```python
level = 3

# Problem:
# print("Level " + level)

# Fix:
print(f"Level {level}")
```

---

## 🎯 8. Try these

Do these in a scratch file. No extra files are needed for this lesson.

1. Create variables for your name and city. Print a sentence with an f-string.
2. Store `"  python  "` in a variable. Print it with `.strip()`, `.upper()`, and `.lower()`.
3. Store your birth year as text. Convert it to `int` and print your age in 2030.
4. Use `//` and `%` to split `17` cookies among `5` friends. Print how many each friend gets and how many remain.
5. Make two booleans: `has_water` and `has_map`. Print `True` only if both are true using `and`.

---

## ✅ 9. Quick check

<details>
<summary>Show answers</summary>

1. `name = "Maya"; city = "Pune"; print(f"{name} lives in {city}.")`
2. `word = "  python  "; print(word.strip()); print(word.upper()); print(word.lower())`
3. `year = "2000"; age = 2030 - int(year); print(age)`
4. `print(17 // 5); print(17 % 5)` → `3` each, `2` remain
5. `has_water = True; has_map = True; print(has_water and has_map)`

</details>

### You learned

- How to store values in named variables
- How to clean and format strings with methods and f-strings
- The difference between `int`, `float`, and `bool`
- How to convert text into numbers
- How to recognize common beginner errors

**Next up:** Lesson 03 — Lists: indexing and organizing values.

---

> [!TIP]
> If something feels confusing, change one line, run it, and observe. Small experiments build strong intuition faster than long explanations.
