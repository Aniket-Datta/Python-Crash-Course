# 🌀 Module 15 — Recursion and Algorithms

*Functions that call themselves, and how searching and sorting really work.*

Works on **Windows**, **macOS**, and **Linux**. You only need Python 3.10+.

| Time | Level | You'll learn | You'll use |
|:---:|:---:|:---|:---|
| ~40 min | Intermediate | Breaking a problem into smaller steps | recursion, base cases, linear and binary search, simple sorts |

---

## 1. A function that calls itself

This is called **recursion**. It needs two parts:

- a **base case**, where it stops;
- a **smaller step**, which moves it closer to the base case.

```python
def countdown(number):
    if number == 0:          # base case
        print("Go!")
        return
    print(number)
    countdown(number - 1)    # smaller step

countdown(3)   # 3, 2, 1, Go!
```

## 2. Recursion that returns a value

```python
def factorial(number):
    if number <= 1:
        return 1
    return number * factorial(number - 1)

print(factorial(4))   # 24
```

Python works it out like this: `4 * 3 * 2 * 1`.

## 3. Lists and strings: first item, then the rest

```python
def add_up(numbers):
    if not numbers:          # an empty list adds up to 0
        return 0
    return numbers[0] + add_up(numbers[1:])

print(add_up([5, 10, 20]))   # 35
```

## 4. Lists inside lists

Recursion is most useful when data is nested and you don't know how deep it goes:

```python
def flatten(items):
    flat = []
    for item in items:
        if isinstance(item, list):       # is this item a list?
            flat.extend(flatten(item))   # extend adds many items
        else:
            flat.append(item)
    return flat

print(flatten([1, [2, [3, 4]], 5]))   # [1, 2, 3, 4, 5]
```

Without a base case, Python stops the function with a `RecursionError` after
about 1000 calls.

## 5. Linear search: check every item

```python
def linear_search(items, target):
    for index, item in enumerate(items):
        if item == target:
            return index
    return -1                # -1 means "not found"

print(linear_search(["pen", "bag", "cup"], "bag"))   # 1
```

## 6. Binary search: cut a sorted list in half

Look at the middle item, then throw away the half that cannot hold the answer.
The list **must be sorted** first:

```python
def binary_search(items, target):
    low = 0
    high = len(items) - 1
    while low <= high:
        middle = (low + high) // 2
        if items[middle] == target:
            return middle
        if items[middle] < target:
            low = middle + 1     # look in the right half
        else:
            high = middle - 1    # look in the left half
    return -1

print(binary_search([3, 8, 15, 20, 42], 20))   # 3
```

For 1000 items, linear search may need 1000 checks. Binary search needs about 10.

## 7. Three simple sorts

| Sort | Idea |
|:---|:---|
| Bubble | swap neighbours that are in the wrong order, again and again |
| Selection | find the smallest item left and put it next |
| Insertion | take each item and slide it into place, like sorting cards |

```python
def bubble_sort(items):
    items = items[:]                     # work on a copy
    for end in range(len(items) - 1, 0, -1):
        for i in range(end):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]   # swap
    return items

print(bubble_sort([5, 2, 9, 1]))   # [1, 2, 5, 9]
```

These are for learning. In real programs use `sorted()`, which is much faster.

---

## 🎯 Try these

1. Write a recursive countdown from 10.
2. Add up a list without a loop or `sum()`.
3. Search a list for a name with linear search.
4. Follow binary search on paper for a list of 7 numbers.

## ✅ Quick check

- Every recursive function needs a base case.
- Each call must work on a smaller problem.
- Binary search is fast, but only works on a sorted list.
- `a, b = b, a` swaps two values.
