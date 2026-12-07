# 📖 Lesson 07 — Input and While Loops

*Get input from a user and repeat actions until the job is done.*

Works on **Windows**, **macOS**, and **Linux**. You only need a terminal and Python 3.10+.

| Time | Level | You'll build | You'll use |
|:---:|:---:|:---:|:---|
| ~30 min | Beginner | A simple interactive prompt loop | `input()`, `int()`, `while`, `break`, `continue` |

---

## 📋 Contents

- [What you need](#-what-you-need)
- [1. Getting user input](#-1-getting-user-input)
- [2. Numbers from input](#-2-numbers-from-input)
- [3. While loops](#-3-while-loops)
- [4. Counters and flags](#-4-counters-and-flags)
- [5. Break and continue](#-5-break-and-continue)
- [6. Avoid infinite loops](#-6-avoid-infinite-loops)
- [7. While loops with lists](#-7-while-loops-with-lists)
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
> `input()` pauses your program and waits for the user to type something. A `while` loop keeps running as long as its condition is `True`.

---

## 1. Getting user input

The `input()` function shows a prompt and returns what the user types.

```python
name = input("What is your name? ")
print("Hello, " + name + "!")
```

Example run:

```text
What is your name? Asha
Hello, Asha!
```

The text inside `input()` is the **prompt**. It tells the user what to type.

```python
city = input("Which city do you live in? ")
print("Nice, " + city + " sounds great.")
```

Example run:

```text
Which city do you live in? Pune
Nice, Pune sounds great.
```

> [!NOTE]
> `input()` always returns a **string**, even if the user types numbers.

---

## 2. Numbers from input

Because `input()` returns a string, convert it before doing math.

```python
age_text = input("How old are you? ")
age = int(age_text)
print("Next year you will be", age + 1)
```

Example run:

```text
How old are you? 20
Next year you will be 21
```

You can convert in one line:

```python
height_cm = int(input("Height in cm: "))
print("Height in meters:", height_cm / 100)
```

Example run:

```text
Height in cm: 175
Height in meters: 1.75
```

Use `int()` for whole numbers and `float()` for decimals:

```python
price = float(input("Price: "))
quantity = int(input("Quantity: "))
total = price * quantity
print("Total:", total)
```

Example run:

```text
Price: 19.99
Quantity: 3
Total: 59.97
```

> [!WARNING]
> If the user types something that is not a number, `int()` or `float()` will raise a `ValueError`.

---

## 3. While loops

A `while` loop repeats as long as its condition is `True`.

```python
count = 1

while count <= 5:
    print("Count:", count)
    count += 1

print("Done!")
```

Output:

```text
Count: 1
Count: 2
Count: 3
Count: 4
Count: 5
Done!
```

What happens:

1. Python checks `count <= 5`.
2. If it is `True`, Python runs the indented block.
3. `count += 1` makes `count` bigger.
4. Python checks the condition again.
5. When the condition becomes `False`, the loop stops.

> [!TIP]
> A `while` loop needs something to change inside it. Otherwise it may never stop.

---

## 4. Counters and flags

### A counter

A counter tracks how many times something happened.

```python
attempt = 0

while attempt < 3:
    attempt += 1
    print("Attempt", attempt)

print("Finished attempts.")
```

Output:

```text
Attempt 1
Attempt 2
Attempt 3
Finished attempts.
```

### A flag

A **flag** is a variable that controls whether a loop should keep going.

```python
active = True
number = 0

while active:
    number += 1
    print("Number:", number)

    if number == 3:
        active = False

print("Loop stopped.")
```

Output:

```text
Number: 1
Number: 2
Number: 3
Loop stopped.
```

Flags are useful when several different conditions can stop the loop.

---

## 5. Break and continue

`break` and `continue` give you more control inside loops.

### `break` stops the loop

```python
number = 0

while True:
    number += 1
    if number == 4:
        break
    print("Number:", number)

print("Exited with break.")
```

Output:

```text
Number: 1
Number: 2
Number: 3
Exited with break.
```

### `continue` skips to the next loop turn

```python
number = 0

while number < 5:
    number += 1
    if number == 3:
        continue
    print("Number:", number)
```

Output:

```text
Number: 1
Number: 2
Number: 4
Number: 5
```

Notice `3` is missing because `continue` skipped the `print()` for that turn.

| Keyword | Effect |
|:---|:---|
| `break` | Exit the loop right now |
| `continue` | Skip the rest of this turn and go back to the condition |

---

## 6. Avoid infinite loops

An **infinite loop** runs forever because its condition never becomes `False`.

```python
count = 1

while count <= 3:
    print(count)
    count += 1
```

Output:

```text
1
2
3
```

This is safe because `count` changes.

A broken version would look like this:

```python
# Warning: infinite loop (do not run)
# count = 1
# while count <= 3:
#     print(count)
```

It never changes `count`, so the condition stays `True`.

> [!WARNING]
> If you accidentally start an infinite loop in a terminal, press `Ctrl + C` to stop it.

---

## 7. While loops with lists

`while` loops are handy when you want to process a list until it is empty.

### Move items from one list to another

```python
unconfirmed = ["asha", "ben", "chloe"]
confirmed = []

while unconfirmed:
    user = unconfirmed.pop()
    print("Verifying:", user)
    confirmed.append(user)

print("Confirmed:", confirmed)
```

Output:

```text
Verifying: chloe
Verifying: ben
Verifying: asha
Confirmed: ['chloe', 'ben', 'asha']
```

### Remove all matching values

```python
pets = ["cat", "dog", "cat", "rabbit", "cat"]

while "cat" in pets:
    pets.remove("cat")

print(pets)
```

Output:

```text
['dog', 'rabbit']
```

A `while` loop works well here because the list changes as you go.

---

## 8. Put it together

This script asks for commands until the user types `quit`. Save it as `prompt_loop.py`, then run it.

```python
# A simple command prompt loop
print("Type 'hello', 'status', or 'quit'.")

message = ""
while message != "quit":
    message = input("Command: ").strip().lower()

    if message == "hello":
        print("Hi there!")
    elif message == "status":
        print("All systems go.")
    elif message == "quit":
        print("Goodbye!")
    else:
        print("Unknown command. Try hello, status, or quit.")
```

Run it:

| System | Command |
|:---|:---|
| Windows | `python prompt_loop.py` |
| macOS / Linux | `python3 prompt_loop.py` |

Example session:

```text
Type 'hello', 'status', or 'quit'.
Command: hello
Hi there!
Command: status
All systems go.
Command: quit
Goodbye!
```

---

## 9. Read the code

| Line or idea | What happens |
|:---|:---|
| `message = ""` | Sets a starting value so the `while` condition can be checked |
| `while message != "quit":` | Keeps looping until the user chooses to quit |
| `input("Command: ")` | Pauses and waits for user text |
| `.strip().lower()` | Cleans extra spaces and makes comparison easier |
| `if` / `elif` / `else` | Chooses what to do for each command |
| Final `"quit"` branch | Prints a goodbye message before the loop ends |

> [!TIP]
> Normalizing input with `.strip().lower()` makes your program friendlier. ` Quit ` and `QUIT` will both work.

---

## 10. When things break

| Problem | What it usually means | What to do |
|:---|:---|:---|
| Program seems stuck | You may have an infinite loop | Press `Ctrl + C`, then fix the loop condition/update |
| `ValueError` when converting input | User typed non-numeric text | Check the input or handle the error later |
| Loop never runs | Starting condition is already `False` | Check the initial variable value |
| Loop runs one extra time | Condition/check is in the wrong place | Check the order of input, test, and `break` |
| `NameError` for `message` | Variable used before assignment | Set a starting value before the `while` line |

Example of a fix:

```python
count = 1

# Problem:
# while count <= 3:
#     print(count)  # count never changes -> infinite loop

# Fix:
while count <= 3:
    print(count)
    count += 1
```

Output:

```text
1
2
3
```

---

## 11. Try these

Do these in a scratch file.

1. Ask the user for their name with `input()` and print a greeting.
2. Ask for a number and print that number multiplied by 2.
3. Use a `while` loop to print numbers from 1 to 5.
4. Make a loop that keeps asking for a word until the user types `quit`.
5. Start with a list of tasks and use `while tasks:` to pop and print each task.

---

## 12. Quick check

<details>
<summary>Show answers</summary>

1. `name = input("Name: ")` then `print("Hello,", name)`.
2. Convert first: `n = int(input("Number: "))`; then `print(n * 2)`.
3. Start at `1`, loop while `count <= 5`, and increase `count` each time.
4. Read with `input()` inside a `while` loop and stop when the value equals `"quit"`.
5. `while tasks:` with `task = tasks.pop()` processes until the list is empty.

</details>

### You learned

- How to read user input with `input()`
- Why input needs conversion for numbers
- How `while` loops repeat as long as a condition is true
- How to use counters, flags, `break`, and `continue`
- How to avoid and stop infinite loops

**Next up:** Lesson 08 - Functions.

---

> [!TIP]
> When a loop misbehaves, print the variable that controls it. Watching the value change makes the bug obvious.
