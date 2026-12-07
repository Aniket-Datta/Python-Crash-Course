# 📖 Lesson 08 — Functions

*Package code into reusable blocks you can name, call, and trust.*

Works on **Windows**, **macOS**, and **Linux**. You only need a terminal and Python 3.10+.

| Time | Level | You'll build | You'll use |
|:---:|:---:|:---:|:---|
| ~35 min | Beginner | A small set of helper functions | `def`, parameters, `return`, defaults, `*args`/`**kwargs` basics |

---

## 📋 Contents

- [What you need](#-what-you-need)
- [1. What is a function?](#-1-what-is-a-function)
- [2. Define and call a function](#-2-define-and-call-a-function)
- [3. Parameters and arguments](#-3-parameters-and-arguments)
- [4. Return values](#-4-return-values)
- [5. Default values](#-5-default-values)
- [6. Keyword arguments](#-6-keyword-arguments)
- [7. Scope and common patterns](#-7-scope-and-common-patterns)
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
> A function is a named recipe. You define it once, then call it whenever you need that work done.

---

## 1. What is a function?

A **function** is a block of code with a name. Instead of repeating the same lines, you put them in a function and **call** it.

Without a function (repeated work):

```python
print("Hello, Asha!")
print("Welcome back.")

print("Hello, Ben!")
print("Welcome back.")
```

Output:

```text
Hello, Asha!
Welcome back.
Hello, Ben!
Welcome back.
```

With a function (reusable):

```python
def greet(name):
    print("Hello, " + name + "!")
    print("Welcome back.")

greet("Asha")
greet("Ben")
```

Output:

```text
Hello, Asha!
Welcome back.
Hello, Ben!
Welcome back.
```

> [!NOTE]
> `def` means "define a function". The indented lines are the function body.

---

## 2. Define and call a function

Defining a function does not run it. You must **call** it.

```python
def say_hello():
    print("Hello!")
    print("Nice to meet you.")

print("Before the call")
say_hello()
print("After the call")
```

Output:

```text
Before the call
Hello!
Nice to meet you.
After the call
```

Rules to remember:

- Use `def` followed by the function name and parentheses `()`.
- End the `def` line with a colon `:`.
- Indent the body (4 spaces is standard).
- Call the function by writing its name followed by `()`.

```python
def show_separator():
    print("-" * 20)

show_separator()
print("Report")
show_separator()
```

Output:

```text
--------------------
Report
--------------------
```

---

## 3. Parameters and arguments

A **parameter** is the name in the function definition. An **argument** is the value you pass when you call it.

```python
def greet(name):      # name is a parameter
    print("Hello,", name)

greet("Asha")         # "Asha" is an argument
greet("Ben")
```

Output:

```text
Hello, Asha
Hello, Ben
```

### Multiple parameters

```python
def describe_pet(animal, name):
    print("I have a", animal + ".")
    print("Its name is", name + ".")

describe_pet("dog", "Milo")
describe_pet("cat", "Luna")
```

Output:

```text
I have a dog.
Its name is Milo.
I have a cat.
Its name is Luna.
```

Order matters when you pass values by position.

---

## 4. Return values

Some functions print. Others **return** a value so you can store it or use it later.

```python
def add(a, b):
    return a + b

result = add(3, 5)
print(result)
print(add(10, 20))
```

Output:

```text
8
30
```

`return` sends a value back to the caller and ends the function.

```python
def full_name(first, last):
    return first + " " + last

name = full_name("Asha", "Patel")
print(name)
print("Welcome,", full_name("Ben", "Singh"))
```

Output:

```text
Asha Patel
Welcome, Ben Singh
```

A function with no `return` gives back `None`:

```python
def show(message):
    print(message)

value = show("Hi")
print("Returned:", value)
```

Output:

```text
Hi
Returned: None
```

> [!TIP]
> Use `print()` to show something to the user. Use `return` when your program needs the value.

---

## 5. Default values

You can give a parameter a **default** value. If the caller does not provide one, the default is used.

```python
def greet(name, greeting="Hello"):
    print(greeting + ",", name + "!")

greet("Asha")
greet("Asha", "Welcome")
greet("Ben", "Good morning")
```

Output:

```text
Hello, Asha!
Welcome, Asha!
Good morning, Ben!
```

Defaults make functions flexible:

```python
def make_price(amount, currency="USD"):
    return currency + " " + str(amount)

print(make_price(20))
print(make_price(20, "INR"))
```

Output:

```text
USD 20
INR 20
```

> [!WARNING]
> Parameters with defaults must come after parameters without defaults.

---

## 6. Keyword arguments

You can name arguments when you call a function. These are **keyword arguments**.

```python
def describe_pet(animal, name):
    print("Animal:", animal)
    print("Name:", name)

describe_pet(animal="dog", name="Milo")
describe_pet(name="Luna", animal="cat")
```

Output:

```text
Animal: dog
Name: Milo
Animal: cat
Name: Luna
```

Keyword arguments make calls easier to read, and their order does not matter.

You can mix positional and keyword arguments (positional first):

```python
def format_name(first, last, upper=False):
    name = first + " " + last
    if upper:
        return name.upper()
    return name

print(format_name("Asha", "Patel"))
print(format_name("Asha", "Patel", upper=True))
```

Output:

```text
Asha Patel
ASHA PATEL
```

---

## 7. Scope and common patterns

### Local variables

A variable created inside a function is **local** to that function.

```python
def make_message():
    message = "Hello from inside"
    print(message)

make_message()
# print(message)  # This would cause NameError
```

Output:

```text
Hello from inside
```

### Using values from outside

A function can read variables defined outside it, but it's clearest to pass values as parameters.

```python
tax_rate = 0.1

def add_tax(price):
    return price + (price * tax_rate)

print(add_tax(100))
print(add_tax(250))
```

Output:

```text
110.0
275.0
```

### A small, clear function

Good functions usually do one job and have a clear name.

```python
def is_even(number):
    return number % 2 == 0

print(is_even(4))
print(is_even(7))
```

Output:

```text
True
False
```

---

## 8. Put it together

This script uses a few small functions to build a report. Save it as `profile_helpers.py`, then run it.

```python
# Small helper functions

def make_full_name(first, last):
    return first + " " + last


def build_profile(first, last, role="student", active=True):
    return {
        "name": make_full_name(first, last),
        "role": role,
        "active": active,
    }


def format_profile(profile):
    status = "active" if profile["active"] else "inactive"
    return profile["name"] + " (" + profile["role"] + ", " + status + ")"


def show_profiles(profiles):
    print("=== Profiles ===")
    for profile in profiles:
        print("-", format_profile(profile))


people = [
    build_profile("Asha", "Patel", role="admin"),
    build_profile("Ben", "Singh"),
    build_profile("Chloe", "Kim", role="guest", active=False),
]

show_profiles(people)
print("Total profiles:", len(people))
```

Run it:

| System | Command |
|:---|:---|
| Windows | `python profile_helpers.py` |
| macOS / Linux | `python3 profile_helpers.py` |

Expected output:

```text
=== Profiles ===
- Asha Patel (admin, active)
- Ben Singh (student, active)
- Chloe Kim (guest, inactive)
Total profiles: 3
```

---

## 9. Read the code

| Line or idea | What happens |
|:---|:---|
| `def make_full_name(first, last):` | Defines a function with two parameters |
| `return first + " " + last` | Sends a value back to the caller |
| `role="student", active=True` | Sets default parameter values |
| `build_profile(...)` | Builds and returns a dictionary |
| `format_profile(profile)` | Takes a dictionary and returns a readable string |
| `show_profiles(profiles)` | Loops through a list and prints each formatted profile |

> [!TIP]
> Small functions are easier to test. You can call `make_full_name("Asha", "Patel")` by itself to check it.

---

## 10. When things break

| Problem | What it usually means | What to do |
|:---|:---|:---|
| `TypeError: greet() missing 1 required positional argument` | You called the function with too few arguments | Pass the required arguments |
| `TypeError: greet() takes 1 positional argument but 2 were given` | Too many arguments passed | Match the function's parameters |
| Function prints nothing / does nothing | You defined it but never called it | Add a function call like `greet("Asha")` |
| `NameError` for a variable inside function | You tried to use a local variable outside | Return the value or use it inside the function |
| `SyntaxError` on `def` line | Missing parentheses or colon | Use `def name():` form |
| `IndentationError` | Body not indented | Indent the function body consistently |

Example of a fix:

```python
def add(a, b):
    return a + b

# Problem:
# print(add(3))  # missing one argument

# Fix:
print(add(3, 5))
```

Output:

```text
8
```

---

## 11. Try these

Do these in a scratch file.

1. Write a function `greet(name)` that prints a greeting.
2. Write a function `square(number)` that returns the number times itself.
3. Write a function `describe_city(city, country="India")` with a default country.
4. Write a function `is_adult(age)` that returns `True` or `False`.
5. Write a function that takes a list of numbers and returns the total.

---

## 12. Quick check

<details>
<summary>Show answers</summary>

1. `def greet(name):` then `print("Hello,", name)`.
2. `def square(number): return number * number`.
3. Put the default last: `def describe_city(city, country="India"):`.
4. `def is_adult(age): return age >= 18`.
5. Loop and add, or use `sum(numbers)` inside the function.

</details>

### You learned

- How to define and call functions
- The difference between parameters and arguments
- How to return values
- How to use default and keyword arguments
- Why scope and small focused functions matter

**Next up:** Lesson 09 - Classes.

---

> [!TIP]
> If you copy-paste the same code twice, that's a good sign you might want a function.
