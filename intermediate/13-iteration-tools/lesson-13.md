# 🔁 Module 13 — Iteration Tools

*Loop, sort and combine lists with less code.*

Works on **Windows**, **macOS**, and **Linux**. You only need Python 3.10+.

| Time | Level | You'll learn | You'll use |
|:---:|:---:|:---|:---|
| ~35 min | Intermediate | Smarter loops and sorting | `enumerate`, `zip`, `lambda`, `key=`, `map`, `filter`, `itertools` |

---

## 1. Count while you loop with enumerate

`enumerate` gives the number and the item together:

```python
for number, name in enumerate(["Asha", "Ravi"], start=1):
    print(number, name)   # 1 Asha, then 2 Ravi
```

Without `start`, counting begins at 0, which matches the list index.

## 2. Walk through two lists with zip

```python
names = ["Asha", "Ravi"]
marks = [90, 75]

for name, mark in zip(names, marks):
    print(name, mark)

print(dict(zip(names, marks)))   # {'Asha': 90, 'Ravi': 75}
```

`zip` stops at the end of the shortest list.

## 3. Tiny functions with lambda

A `lambda` is a one-line function without a name:

```python
double = lambda number: number * 2
print(double(5))   # 10
```

Use `def` when you want to give a function a name. A `lambda` is most useful
when it is passed straight into another function, as in the next step.

## 4. Sort by anything with key

`key` is a function that returns the value to sort by:

```python
students = [("Asha", 90), ("Ravi", 75), ("Meera", 90)]

print(sorted(["banana", "fig", "apple"], key=len))   # ['fig', 'apple', 'banana']
print(sorted(students, key=lambda s: s[1]))          # Ravi comes first
print(max(students, key=lambda s: s[1]))             # ('Asha', 90)

# Two rules: marks from high to low, then name from A to Z
print(sorted(students, key=lambda s: (-s[1], s[0])))
```

`reverse=True` turns the order around. `min` and `max` accept `key` too.

## 5. Change and pick items with map and filter

```python
prices = [10, 45, 900]

print(list(map(lambda p: p * 2, prices)))        # [20, 90, 1800]
print(list(filter(lambda p: p > 40, prices)))    # [45, 900]
```

Both are lazy, so wrap them in `list()` to see the result. A comprehension does
the same job: `[p * 2 for p in prices]`.

## 6. Ask yes-or-no questions with any and all

```python
marks = [90, 75, 40]
print(any(m >= 80 for m in marks))   # True   - at least one
print(all(m >= 50 for m in marks))   # False  - not every one
```

## 7. Loop backwards with reversed

```python
for number in reversed([1, 2, 3]):
    print(number)   # 3, 2, 1
```

## 8. Ready-made loops in itertools

```python
from itertools import accumulate, chain, combinations, product, zip_longest

print(list(chain([1, 2], [3])))                  # [1, 2, 3]
print(list(product(["S", "M"], ["red"])))        # [('S', 'red'), ('M', 'red')]
print(list(combinations(["A", "B", "C"], 2)))    # [('A', 'B'), ('A', 'C'), ('B', 'C')]
print(list(accumulate([10, 20, 30])))            # [10, 30, 60]
print(list(zip_longest([1, 2], ["a"], fillvalue="-")))   # [(1, 'a'), (2, '-')]
```

| Tool | What it does |
|:---|:---|
| `chain` | joins lists end to end |
| `product` | every way to pick one item from each list |
| `combinations` | every group of a given size, order ignored |
| `accumulate` | running total |
| `zip_longest` | `zip` that continues to the end of the longest list |

---

## 🎯 Try these

1. Print a numbered shopping list with `enumerate`.
2. Turn two lists into a dictionary with `zip`.
3. Sort a list of `(name, age)` tuples by age.
4. List every pair from 4 names with `combinations`.

## ✅ Quick check

- `enumerate` counts, `zip` pairs lists up.
- `key=` decides what `sorted`, `min` and `max` compare.
- `any` needs one `True`; `all` needs every one.
- `map`, `filter` and `itertools` are lazy: use `list()` to see the items.
