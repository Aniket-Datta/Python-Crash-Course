# 📖 Lesson 06 — Dictionaries: Key-Value Data

*Store information in pairs so you can look it up by name.*

Works on **Windows**, **macOS**, and **Linux**. You only need a terminal and Python 3.10+.

| Time | Level | You'll build | You'll use |
|:---:|:---:|:---:|:---|
| ~30 min | Beginner | A simple contact card | Dictionaries, keys, values, `.get()`, loops |

---

## 📋 Contents

- [What you need](#-what-you-need)
- [1. What is a dictionary?](#-1-what-is-a-dictionary)
- [2. Create and read values](#-2-create-and-read-values)
- [3. Add and change values](#-3-add-and-change-values)
- [4. Remove values safely](#-4-remove-values-safely)
- [5. Avoid missing-key errors](#-5-avoid-missing-key-errors)
- [6. Loop through a dictionary](#-6-loop-through-a-dictionary)
- [7. Dictionaries and lists together](#-7-dictionaries-and-lists-together)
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
> A list is great when order matters. A dictionary is great when you want to find a value by its name (its key).

---

## ✅ 1. What is a dictionary?

A **dictionary** stores data as **key-value pairs**.

```python
person = {"name": "Asha", "age": 20}
print(person)
```

Output:

```text
{'name': 'Asha', 'age': 20}
```

Think of a key like a label:

| Key | Value |
|:---|:---|
| `"name"` | `"Asha"` |
| `"age"` | `20` |

> [!NOTE]
> Dictionary keys are usually strings. Values can be strings, numbers, booleans, lists, or even other dictionaries.

---

## 🔎 2. Create and read values

Use square brackets with a key to read a value.

```python
person = {
    "name": "Asha",
    "age": 20,
    "city": "Pune",
}

print(person["name"])
print(person["age"])
print(person["city"])
```

Output:

```text
Asha
20
Pune
```

You can store different kinds of values:

```python
laptop = {
    "brand": "Nova",
    "ram_gb": 16,
    "is_new": True,
}

print(laptop["brand"])
print(laptop["ram_gb"])
print(laptop["is_new"])
```

Output:

```text
Nova
16
True
```

---

## ✏️ 3. Add and change values

Dictionaries are **mutable**, which means you can change them after creation.

### Change an existing value

```python
person = {"name": "Asha", "age": 20}
person["age"] = 21
print(person)
```

Output:

```text
{'name': 'Asha', 'age': 21}
```

### Add a new key-value pair

```python
person = {"name": "Asha", "age": 20}
person["city"] = "Pune"
person["email"] = "asha@example.com"
print(person)
```

Output:

```text
{'name': 'Asha', 'age': 20, 'city': 'Pune', 'email': 'asha@example.com'}
```

> [!TIP]
> Assigning to a key updates it if it exists, or creates it if it does not.

---

## 🧹 4. Remove values safely

Sometimes you need to remove a key.

### `del` removes a key

```python
person = {"name": "Asha", "age": 20, "city": "Pune"}
del person["city"]
print(person)
```

Output:

```text
{'name': 'Asha', 'age': 20}
```

### `pop()` removes and returns a value

```python
person = {"name": "Asha", "age": 20, "city": "Pune"}
city = person.pop("city")

print(city)
print(person)
```

Output:

```text
Pune
{'name': 'Asha', 'age': 20}
```

> [!WARNING]
> `del` and direct access like `person["city"]` cause a `KeyError` if the key is missing.

---

## 🛡️ 5. Avoid missing-key errors

If you are not sure a key exists, use `.get()`.

```python
person = {"name": "Asha", "age": 20}

print(person.get("city"))
print(person.get("city", "Unknown"))
```

Output:

```text
None
Unknown
```

- `get("city")` returns `None` when the key is missing.
- `get("city", "Unknown")` returns the default value you chose.

You can also check with `in`:

```python
person = {"name": "Asha", "age": 20}

if "email" in person:
    print("Email:", person["email"])
else:
    print("No email on file.")
```

Output:

```text
No email on file.
```

---

## 🔁 6. Loop through a dictionary

Dictionaries can be looped in a few useful ways.

### Loop through keys

```python
person = {"name": "Asha", "age": 20, "city": "Pune"}

for key in person:
    print(key)
```

Output:

```text
name
age
city
```

### Loop through key-value pairs

```python
person = {"name": "Asha", "age": 20, "city": "Pune"}

for key, value in person.items():
    print(key, "->", value)
```

Output:

```text
name -> Asha
age -> 20
city -> Pune
```

### Loop through values

```python
scores = {"math": 88, "science": 92, "english": 85}

for score in scores.values():
    print(score)
```

Output:

```text
88
92
85
```

---

## 🧩 7. Dictionaries and lists together

Real data often mixes lists and dictionaries.

### A list of dictionaries

```python
users = [
    {"name": "Asha", "role": "admin"},
    {"name": "Ben", "role": "member"},
    {"name": "Chloe", "role": "member"},
]

for user in users:
    print(user["name"], "-", user["role"])
```

Output:

```text
Asha - admin
Ben - member
Chloe - member
```

### A dictionary containing a list

```python
person = {
    "name": "Asha",
    "skills": ["Python", "Git", "SQL"],
}

print(person["name"])
print(person["skills"])
print(person["skills"][0])
```

Output:

```text
Asha
['Python', 'Git', 'SQL']
Python
```

---

## 🧪 8. Put it together

This script builds a small contact card. Save it as `contact_card.py`, then run it.

```python
# A simple contact card
contact = {
    "name": "Asha",
    "age": 20,
    "city": "Pune",
    "skills": ["Python", "Git"],
}

# Add and update information
contact["email"] = "asha@example.com"
contact["age"] = 21
contact["skills"].append("SQL")

# Read values safely
phone = contact.get("phone", "Not provided")

print("=== Contact Card ===")
print("Name:", contact["name"])
print("Age:", contact["age"])
print("City:", contact["city"])
print("Email:", contact["email"])
print("Phone:", phone)

print("Skills:")
for skill in contact["skills"]:
    print("-", skill)

print("All fields:")
for key, value in contact.items():
    print(key, "->", value)
```

Run it:

| System | Command |
|:---|:---|
| Windows | `python contact_card.py` |
| macOS / Linux | `python3 contact_card.py` |

Expected output:

```text
=== Contact Card ===
Name: Asha
Age: 21
City: Pune
Email: asha@example.com
Phone: Not provided
Skills:
- Python
- Git
- SQL
All fields:
name -> Asha
age -> 21
city -> Pune
skills -> ['Python', 'Git', 'SQL']
email -> asha@example.com
```

---

## 🔍 9. Read the code

| Line or idea | What happens |
|:---|:---|
| `contact = {...}` | Creates a dictionary with key-value pairs |
| `contact["email"] = ...` | Adds a new key |
| `contact["age"] = 21` | Updates an existing key |
| `contact["skills"].append("SQL")` | Changes a list stored inside the dictionary |
| `contact.get("phone", "Not provided")` | Reads a missing key safely with a default |
| `for key, value in contact.items():` | Loops through each pair |

> [!TIP]
> When a value is a list, you can use list tools on it. Here `contact["skills"]` is a list, so `.append()` works.

---

## 🛠️ 10. When things break

| Problem | What it usually means | What to do |
|:---|:---|:---|
| `KeyError: 'phone'` | The key does not exist | Use `.get()` or check with `in` |
| `TypeError: unhashable type: 'list'` | A list was used as a key | Use a string/number/tuple key instead |
| Value did not change | You assigned to the wrong key name | Check spelling and key names |
| `SyntaxError` in dictionary | Missing comma or colon | Check `:` between key/value and `,` between pairs |
| Loop prints only keys | You looped over the dict directly | Use `.items()` for key and value |

Example of a fix:

```python
person = {"name": "Asha"}

# Problem:
# print(person["city"])

# Fix:
print(person.get("city", "Unknown"))
```

Output:

```text
Unknown
```

---

## 💪 11. Try these

Do these in a scratch file.

1. Create a dictionary for a book with `title`, `author`, and `year`. Print each value.
2. Add a new key `price` to the book dictionary, then change the `year`.
3. Make a dictionary with your favorite movie. Use `.get()` to safely read a missing `rating` key.
4. Create a dictionary of three countries and capitals. Loop through it and print `country -> capital`.
5. Make a list of two dictionaries, where each dictionary represents a student with `name` and `score`.

---

## ✅ 12. Quick check

<details>
<summary>Show answers</summary>

1. `book["title"]`, `book["author"]`, `book["year"]`.
2. `book["price"] = 399` adds it; `book["year"] = 2024` changes it.
3. `movie.get("rating", "No rating")` avoids a `KeyError`.
4. `for country, capital in capitals.items(): print(country, "->", capital)`.
5. Use a list like `[{"name": "Asha", "score": 90}, {"name": "Ben", "score": 85}]`.

</details>

### You learned

- What a dictionary is and when to use one
- How to create, read, add, change, and remove key-value pairs
- How to avoid missing-key errors with `.get()` and `in`
- How to loop through keys, values, and items
- How to combine dictionaries with lists

**Next up:** Lesson 07 - Input and while loops.

---

> [!TIP]
> When data has a natural label, a dictionary is usually clearer than a list. `"name"` is easier to remember than index `0`.
