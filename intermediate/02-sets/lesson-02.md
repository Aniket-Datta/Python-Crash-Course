# 🧺 Module 02 — Sets

*Store unique values and compare groups quickly.*

Works on **Windows**, **macOS**, and **Linux**. You only need Python 3.10+.

| Time | Level | You'll learn | You'll use |
|:---:|:---:|:---|:---|
| ~25 min | Intermediate | Unique collections and set maths | `set()`, `add`, `union`, `intersection`, `difference` |

---

## 1. What is a set?

A **set** is an unordered collection with **no duplicates**. Use `{}` with
values, or `set()`.

```python
colors = {"red", "green", "red", "blue"}
print(colors)        # {'red', 'green', 'blue'} - duplicate dropped
print(len(colors))   # 3
```

> An empty set is `set()`, never `{}` (that makes an empty dict).

## 2. Add and remove

```python
s = {1, 2, 3}
s.add(4)
s.discard(2)   # discard does not error if missing
print(s)       # {1, 3, 4}
```

## 3. Membership is fast

```python
banned = {"spam", "bot"}
print("bot" in banned)   # True
```

## 4. Set maths

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)   # union: everything        {1,2,3,4,5,6}
print(a & b)   # intersection: in both    {3,4}
print(a - b)   # difference: in a not b    {1,2}
print(a ^ b)   # symmetric difference      {1,2,5,6}
```

## 5. Remove duplicates from a list

```python
names = ["asha", "ravi", "asha", "meera"]
unique = set(names)
print(sorted(unique))   # ['asha', 'meera', 'ravi']
```

---

## 🎯 Try these

1. Build a set from a list with duplicates and print its length.
2. Find the common items between two sets with `&`.
3. Find items in one set but not another with `-`.
4. Check membership with `in`.

## ✅ Quick check

- Sets drop duplicates and have no order.
- `set()` is the empty set.
- `|` union, `&` intersection, `-` difference, `^` symmetric difference.
