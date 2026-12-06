# 📚 Lesson 03 — Lists: Indexing and Organizing Values

*Keep several values in one place, reach them by position, and change them safely.*

Works on **Windows**, **macOS**, and **Linux**. You only need a terminal and Python 3.10+.

| ⏱️ Time | 🧠 Level | 🎯 You'll build | 🧰 You'll use |
|:---:|:---:|:---:|:---|
| ~20 min | Beginner | A small task list | Lists, indexes, slicing, list methods |

---

## 📋 Contents

- [What you need](#-what-you-need)
- [1. One name, many values](#-1-one-name-many-values)
- [2. Indexing](#-2-indexing)
- [3. Change an item](#-3-change-an-item)
- [4. Count, add, and remove](#-4-count-add-and-remove)
- [5. Slice a list](#-5-slice-a-list)
- [6. Put it together](#-6-put-it-together)
- [7. Read the code](#-7-read-the-code)
- [8. When things break](#-8-when-things-break)
- [9. Try these](#-9-try-these)
- [10. Quick check](#-10-quick-check)

---

## 🧰 What you need

- **Python 3.10 or newer**
- **A terminal** — PowerShell, Command Prompt, Terminal, or any shell
- **A plain-text editor** — VS Code, IDLE, Notepad, or your favorite

> [!TIP]
> Run each example first. Then change one value and run it again. Lists become easier when you watch them change.

---

## 🗂 1. One name, many values

A **list** keeps several values together in one ordered container. Use square brackets and separate the values with commas.

```python
tasks = ["read", "write", "review"]
print(tasks)
```

Output:

```text
['read', 'write', 'review']
```

A list can hold different types:

```python
profile = ["Ada", 36, True]
print(profile)
```

Output:

```text
['Ada', 36, True]
```

It can also be empty, and it can contain repeated values:

```python
empty = []
tags = ["python", "python", "beginner"]
```

| Feature | Meaning |
|:---|:---|
| **Ordered** | Items keep the order you gave them |
| **Changeable** | You can replace, add, or remove items |
| **Mixed types** | One list can hold text, numbers, and booleans |
| **Duplicates allowed** | The same value can appear more than once |

> [!NOTE]
> Use a plural name for a list when it makes sense: `tasks`, `scores`, `colors`. It reminds you that the name points at many values.

---

## 🔢 2. Indexing

Each item has a position called an **index**. Python starts counting at `0`.

```python
tasks = ["read", "write", "review"]

print(tasks[0])
print(tasks[1])
print(tasks[2])
```

Output:

```text
read
write
review
```

| Index | Item |
|:---:|:---|
| `0` | `read` |
| `1` | `write` |
| `2` | `review` |

### Negative indexes

A negative index counts from the end:

```python
tasks = ["read", "write", "review"]

print(tasks[-1])
print(tasks[-2])
print(tasks[-3])
```

Output:

```text
review
write
read
```

| Negative index | Item |
|:---:|:---|
| `-1` | last item |
| `-2` | second-to-last item |
| `-3` | third-to-last item |

> [!WARNING]
> `tasks[3]` does not exist in a three-item list. The valid indexes are `0`, `1`, and `2`, or `-1`, `-2`, and `-3`.

---

## ✏ 3. Change an item

Lists are **mutable**: you can replace an item without creating a new list.

```python
tasks = ["read", "write", "review"]
tasks[1] = "practice"

print(tasks)
```

Output:

```text
['read', 'practice', 'review']
```

The list stayed the same length. Only the item at index `1` changed.

You can also change an item to a different type:

```python
answers = [True, False, True]
answers[1] = "not sure"

print(answers)
```

Output:

```text
[True, 'not sure', True]
```

> [!TIP]
> Keep a list focused on one kind of value when you can. A list of names should usually stay a list of names.

---

## 📏 4. Count, add, and remove

### Count the items

`len()` returns how many items are in the list.

```python
tasks = ["read", "write", "review"]
print(len(tasks))
```

Output:

```text
3
```

### Add items

| Action | Code | Result |
|:---|:---|:---|
| Add to the end | `tasks.append("ship")` | Adds one item at the end |
| Add at a position | `tasks.insert(1, "plan")` | Inserts before index `1` |

```python
tasks = ["read", "write", "review"]

tasks.append("ship")
tasks.insert(1, "plan")

print(tasks)
```

Output:

```text
['read', 'plan', 'write', 'review', 'ship']
```

### Remove items

| Action | Code | Result |
|:---|:---|:---|
| Remove the last item | `tasks.pop()` | Removes and returns the last item |
| Remove by index | `tasks.pop(0)` | Removes and returns the first item |
| Remove by value | `tasks.remove("plan")` | Removes the first matching value |
| Delete by index | `del tasks[0]` | Deletes the item at index `0` |

```python
tasks = ["read", "plan", "write", "review"]

finished = tasks.pop()
tasks.remove("plan")
del tasks[0]

print("Finished:", finished)
print("Left:", tasks)
```

Output:

```text
Finished: review
Left: ['write']
```

> [!NOTE]
> `pop()` gives you the removed value back. `remove()` and `del` do not return the removed item.

> [!WARNING]
> Call `pop()` only when the list has items. On an empty list, it raises `IndexError`.

---

## ✂ 5. Slice a list

A **slice** makes a new list from part of a list. Write `list[start:stop]`.

- `start` is included.
- `stop` is excluded.
- Reading a slice does not change the original list.

```python
numbers = [10, 20, 30, 40, 50]

print(numbers[1:4])
print(numbers[:2])
print(numbers[3:])
print(numbers[:])
```

Output:

```text
[20, 30, 40]
[10, 20]
[40, 50]
[10, 20, 30, 40, 50]
```

| Slice | Meaning |
|:---|:---|
| `numbers[1:4]` | Items at indexes `1`, `2`, and `3` |
| `numbers[:2]` | From the start up to index `2` |
| `numbers[3:]` | From index `3` to the end |
| `numbers[:]` | A copy of the whole list |

Negative indexes work in slices too:

```python
numbers = [10, 20, 30, 40, 50]

print(numbers[-2:])
print(numbers[:-2])
```

Output:

```text
[40, 50]
[10, 20, 30]
```

> [!WARNING]
> Slicing returns a new list. Replacing an item in the new list does not change the original list.

---

## 🧩 6. Put it together

```python
# A small task list
tasks = ["read", "write", "review"]

print("Start:", tasks)
print("First:", tasks[0])
print("Last:", tasks[-1])
print("Count:", len(tasks))

tasks[1] = "practice"
tasks.append("ship")
tasks.insert(1, "plan")
print("Updated:", tasks)

done = tasks.pop()
print("Finished:", done)
print("After pop:", tasks)

tasks.remove("plan")
del tasks[0]
print("Final:", tasks)
# The list now has two items, so both slices show the same items.
print("First two:", tasks[:2])
print("Last two:", tasks[-2:])
```

Expected output:

```text
Start: ['read', 'write', 'review']
First: read
Last: review
Count: 3
Updated: ['read', 'plan', 'practice', 'review', 'ship']
Finished: ship
After pop: ['read', 'plan', 'practice', 'review']
Final: ['practice', 'review']
First two: ['practice', 'review']
Last two: ['practice', 'review']
```

---

## 🔎 7. Read the code

| Line or expression | What happens |
|:---|:---|
| `tasks = ["read", "write", "review"]` | Creates a list with three items |
| `tasks[0]` | Reads the first item |
| `tasks[-1]` | Reads the last item |
| `len(tasks)` | Counts the items |
| `tasks[1] = "practice"` | Replaces the item at index `1` |
| `tasks.append("ship")` | Adds `ship` at the end |
| `tasks.insert(1, "plan")` | Inserts `plan` before index `1` |
| `tasks.pop()` | Removes and returns the last item |
| `tasks.remove("plan")` | Removes the first `plan` it finds |
| `del tasks[0]` | Deletes the item at index `0` |
| `tasks[:2]` | Copies the first two items |

> [!TIP]
> When a list result looks wrong, print the whole list after every change. That shows exactly which step changed it.

---

## 🛠 8. When things break

| Message | Usual cause | Fix |
|:---|:---|:---|
| `IndexError: list index out of range` | The index is outside the valid range — too high, too low, or the list is empty | Check `len(list)` and the index |
| `ValueError: list.remove(x): x not in list` | The value you tried to remove is not there | Check the value and print the list before removing |
| `TypeError: 'list' object is not callable` | You wrote `tasks()` instead of `tasks[0]` | Use square brackets for indexing |
| `TypeError: can only concatenate list (not "str") to list` | You used `+` with a list and a string | Use `.append()` to add one item |
| `NameError: name 'tasks' is not defined` | The list was not created before you used it | Create the list first, then use it |

Example of a fix:

```python
tasks = ["read", "write"]

# Problem:
# print(tasks[2])

# Fix: use an index that exists
print("Count:", len(tasks))
print(tasks[1])
```

Output:

```text
Count: 2
write
```

---

## 🎯 9. Try these

Do these in a scratch file. No extra files are needed for this lesson.

1. Create a `colors` list with three colors. Print the first item, the last item, and the count.
2. Create `scores = [10, 20, 30]`. Change the middle value to `25` and print the list.
3. Start with `["plan", "build"]`. Append `"test"` and insert `"design"` at index `1`. Print the result.
4. Create `queue = ["A", "B", "C"]`. Remove the last item with `pop()`, then remove `"A"` with `remove()`. Print the value returned by `pop()` and the remaining list.
5. Create `letters = ["a", "b", "c", "d", "e"]`. Print the first two items, the last two items, and `letters[1:4]`.

---

## ✅ 10. Quick check

<details>
<summary>Show answers</summary>

1. `items = ["pen", "book", "bag"]` → `items[-1]` is `"bag"`.
2. `nums = [1, 2, 3]; nums[1] = 9` → `[1, 9, 3]`.
3. `colors = ["red", "blue"]; colors.append("green")` → `["red", "blue", "green"]`.
4. `queue = ["a", "b", "c"]; queue.pop(0)` returns `"a"` and leaves `["b", "c"]`.
5. `word = ["p", "y", "t", "h", "o", "n"]; word[1:4]` → `["y", "t", "h"]`.

</details>

### You learned

- How to create and read a list
- How positive and negative indexing work
- How to change, add, and remove items
- How to copy part of a list with slicing
- How to recognize common list errors

**Next up:** Lesson 04 — List operations: loops, ranges, and slices.

---

> [!TIP]
> Lists reward experimentation. Add an item, remove it, slice the list, and print after every step. The feedback loop is the lesson.
