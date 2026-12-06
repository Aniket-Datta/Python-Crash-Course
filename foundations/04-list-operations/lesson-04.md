# 🔁 Lesson 04 — List Operations: Loops, Ranges, and Slices

*Work through many values without repeating the same line again and again.*

Works on **Windows**, **macOS**, and **Linux**. You only need a terminal and Python 3.10+.

| ⏱️ Time | 🧠 Level | 🎯 You'll build | 🧰 You'll use |
|:---:|:---:|:---:|:---|
| ~25 min | Beginner | A small score report | `for` loops, `range()`, slices, list building |

---

## 📋 Contents

- [What you need](#-what-you-need)
- [1. Loop through a list](#-1-loop-through-a-list)
- [2. Do something for each item](#-2-do-something-for-each-item)
- [3. Build a new list](#-3-build-a-new-list)
- [4. Count with range](#-4-count-with-range)
- [5. Useful number helpers](#-5-useful-number-helpers)
- [6. Slices in action](#-6-slices-in-action)
- [7. A compact shortcut](#-7-a-compact-shortcut)
- [8. Put it together](#-8-put-it-together)
- [9. Read the code](#-9-read-the-code)
- [10. When things break](#-10-when-things-break)
- [11. Try these](#-11-try-these)
- [12. Quick check](#-12-quick-check)

---

## 🧰 What you need

- **Python 3.10 or newer**
- **A terminal** — PowerShell, Command Prompt, Terminal, or any shell
- **A plain-text editor** — VS Code, IDLE, Notepad, or your favorite

> [!TIP]
> Loops are where Python starts saving you real effort. Type the examples, then change the list and run them again.

---

## 🔂 1. Loop through a list

A **loop** repeats code for each item in a collection. A `for` loop reads naturally:

```python
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)
```

Output:

```text
apple
banana
mango
```

Read it like this: “for each `fruit` in `fruits`, print it.”

### Indentation matters

The indented line belongs to the loop. Python uses spaces to know what is inside the loop.

```python
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(f"I like {fruit}")

print("Done")
```

Output:

```text
I like apple
I like banana
I like mango
Done
```

`Done` prints once because it is not indented under the loop.

> [!NOTE]
> Use 4 spaces for indentation. Most editors insert them when you press Tab.

---

## 🛠 2. Do something for each item

Inside a loop, you can calculate, build text, or make decisions later. For now, focus on repeating one clear action.

```python
prices = [10, 20, 30]

for price in prices:
    print(f"Price: ${price}")
```

Output:

```text
Price: $10
Price: $20
Price: $30
```

### When you need the position

Most of the time, looping directly over the list is best. If you need the index too, use `range(len(...))`.

```python
colors = ["red", "green", "blue"]

for index in range(len(colors)):
    print(f"{index}: {colors[index]}")
```

Output:

```text
0: red
1: green
2: blue
```

| Style | Use it when |
|:---|:---|
| `for item in items:` | You only need each value |
| `for i in range(len(items)):` | You need the index number |

> [!TIP]
> Prefer the first style when you can. It is shorter and easier to read.

---

## 🧱 3. Build a new list

A common pattern is: start with an empty list, loop through old values, and `append()` new results.

```python
numbers = [1, 2, 3, 4]
doubled = []

for number in numbers:
    doubled.append(number * 2)

print(doubled)
```

Output:

```text
[2, 4, 6, 8]
```

You can also keep a running total with a variable:

```python
scores = [5, 10, 15]
total = 0

for score in scores:
    total = total + score

print(total)
```

Output:

```text
30
```

> [!NOTE]
> Create the empty list or total **before** the loop. If you create it inside the loop, it resets every time.

---

## 🔢 4. Count with range

`range()` gives you a sequence of numbers. It is useful when you want to repeat something a set number of times.

### `range(stop)`

Starts at `0` and stops **before** `stop`.

```python
for number in range(5):
    print(number)
```

Output:

```text
0
1
2
3
4
```

### `range(start, stop)`

Starts at `start` and stops before `stop`.

```python
for number in range(2, 6):
    print(number)
```

Output:

```text
2
3
4
5
```

### `range(start, stop, step)`

`step` controls the jump.

```python
for number in range(0, 11, 2):
    print(number)
```

Output:

```text
0
2
4
6
8
10
```

### See range values as a list

`range()` is not a list by itself, but you can turn it into one:

```python
numbers = list(range(1, 6))
print(numbers)
```

Output:

```text
[1, 2, 3, 4, 5]
```

> [!WARNING]
> The stop value is not included. `range(1, 6)` gives `1` through `5`, not `6`.

---

## 📊 5. Useful number helpers

Python has built-in helpers for number lists:

```python
scores = [12, 7, 18, 10]

print(min(scores))
print(max(scores))
print(sum(scores))
```

Output:

```text
7
18
47
```

| Helper | What it gives you |
|:---|:---|
| `min(list)` | Smallest value |
| `max(list)` | Largest value |
| `sum(list)` | Total of all values |

You can combine them with `len()`:

```python
scores = [12, 7, 18, 10]
average = sum(scores) / len(scores)
print(average)
```

Output:

```text
11.75
```

---

## ✂️ 6. Slices in action

You already saw slices in Lesson 03. They are also handy with loops.

```python
players = ["Asha", "Ben", "Chloe", "Dev", "Eli"]
first_three = players[:3]

for player in first_three:
    print(player)
```

Output:

```text
Asha
Ben
Chloe
```

A slice makes a new list, so the original stays the same:

```python
players = ["Asha", "Ben", "Chloe", "Dev", "Eli"]
middle = players[1:4]

print(middle)
print(players)
```

Output:

```text
['Ben', 'Chloe', 'Dev']
['Asha', 'Ben', 'Chloe', 'Dev', 'Eli']
```

---

## ⚡ 7. A compact shortcut

Sometimes you want to build a new list from an old one in a single line. Python supports a compact form called a **list comprehension**.

```python
numbers = [1, 2, 3, 4]
doubled = [number * 2 for number in numbers]
print(doubled)
```

Output:

```text
[2, 4, 6, 8]
```

This does the same job as the longer loop version:

```python
numbers = [1, 2, 3, 4]
doubled = []

for number in numbers:
    doubled.append(number * 2)

print(doubled)
```

Output:

```text
[2, 4, 6, 8]
```

> [!TIP]
> If the one-line version feels hard to read, use the normal loop. Clear code is better than short code.

---

## 🧪 8. Put it together

This small script makes a score report. Save it as `score_report.py`, then run it.

```python
# A tiny score report
scores = [12, 18, 9, 15, 20]
bonus_scores = []

for score in scores:
    bonus_scores.append(score + 2)

print("Scores:", scores)
print("Bonus scores:", bonus_scores)
print("Count:", len(scores))
print("Total:", sum(scores))
print("Highest:", max(scores))
print("Lowest:", min(scores))
print("Average:", sum(scores) / len(scores))

print("First three scores:")
for score in scores[:3]:
    print(f"- {score}")

print("Even numbers from range:")
even_numbers = list(range(2, 11, 2))
print(even_numbers)
```

Run it:

| System | Command |
|:---|:---|
| Windows | `python score_report.py` |
| macOS / Linux | `python3 score_report.py` |

Expected output:

```text
Scores: [12, 18, 9, 15, 20]
Bonus scores: [14, 20, 11, 17, 22]
Count: 5
Total: 74
Highest: 20
Lowest: 9
Average: 14.8
First three scores:
- 12
- 18
- 9
Even numbers from range:
[2, 4, 6, 8, 10]
```

---

## 🔎 9. Read the code

| Line or idea | What happens |
|:---|:---|
| `for score in scores:` | Repeats once for each score |
| `bonus_scores = []` | Creates an empty list before the loop |
| `bonus_scores.append(score + 2)` | Adds a new calculated value |
| `total = total + score` | Grows a running total |
| `range(2, 11, 2)` | Produces `2, 4, 6, 8, 10` |
| `sum(scores) / len(scores)` | Calculates the average |
| `scores[:3]` | Takes the first three items as a new list |
| `[number * 2 for number in numbers]` | Builds a new list in one line |

> [!TIP]
> If a loop feels confusing, add a `print()` inside it. Watching each step is a great way to understand what Python is doing.

---

## 🚑 10. When things break

| Problem | What it usually means | What to do |
|:---|:---|:---|
| `IndentationError: expected an indented block` | The loop body is missing indentation | Indent the line under `for` |
| `IndentationError: unexpected indent` | A line is indented when it should not be | Line up code with the correct block |
| Loop prints only one value | The `print()` is outside the loop | Indent it if it should repeat |
| `NameError` inside loop | The variable name does not match | Use the same name after `for` and inside the loop |
| `TypeError: unsupported operand type(s)` | You tried math on the wrong type | Check the values in your list |

Example of a fix:

```python
numbers = [1, 2, 3]

# Problem:
# for number in numbers:
# print(number)

# Fix:
for number in numbers:
    print(number)
```

Output:

```text
1
2
3
```

---

## 🧪 11. Try these

Do these in a scratch file.

1. Make a list of 4 cities. Use a `for` loop to print each city.
2. Use `range(1, 6)` to print the numbers 1 to 5.
3. Make a list of numbers and build a new list containing each number multiplied by 3.
4. Make a list of numbers. Print the total, smallest, and largest value.
5. Make a list of 5 names. Print the first two names using a slice, then loop over that slice.

---

## ✅ 12. Quick check

<details>
<summary>Show answers</summary>

1. `cities = ["Delhi", "Pune", "Goa", "Jaipur"]`; then `for city in cities: print(city)`
2. `for number in range(1, 6): print(number)`
3. Start with `tripled = []`, loop over numbers, and `append(number * 3)`
4. Use `sum(numbers)`, `min(numbers)`, and `max(numbers)`
5. `names[:2]` gives the first two names; loop with `for name in names[:2]: print(name)`

</details>

### You learned

- How to repeat work with a `for` loop
- How to loop over values and when to loop with indexes
- How to use `range()` with stop, start/stop, and step
- How to build a new list and keep a running total
- How to use `min()`, `max()`, `sum()`, slices, and a simple list comprehension

**Next up:** Lesson 05 — Conditionals: making decisions with `if`, `elif`, and `else`.

---

> [!TIP]
> When a loop surprises you, make the list smaller and print each step. Small examples make patterns obvious.
