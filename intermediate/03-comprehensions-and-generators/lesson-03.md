# 🧵 Module 03 — Comprehensions and Generators

*Build collections in one line, and stream values lazily.*

Works on **Windows**, **macOS**, and **Linux**. You only need Python 3.10+.

| Time | Level | You'll learn | You'll use |
|:---:|:---:|:---|:---|
| ~30 min | Intermediate | Compact building and lazy streams | list/dict/set comprehensions, generators, `yield` |

---

## 1. List comprehension recap

```python
squares = [n ** 2 for n in range(1, 6)]   # [1, 4, 9, 16, 25]
```

Add a condition at the end to filter:

```python
evens = [n for n in range(10) if n % 2 == 0]   # [0, 2, 4, 6, 8]
```

## 2. Dict comprehension

```python
lengths = {word: len(word) for word in ["hi", "hello"]}
print(lengths)   # {'hi': 2, 'hello': 5}
```

## 3. Set comprehension

```python
first_letters = {name[0] for name in ["asha", "amit", "ravi"]}
print(first_letters)   # {'a', 'r'}
```

## 4. Nested comprehension

```python
pairs = [(x, y) for x in range(2) for y in range(2)]
print(pairs)   # [(0,0), (0,1), (1,0), (1,1)]
```

## 5. Generator expressions

Use `()` instead of `[]` for a **generator**: it produces values one at a
time instead of building the whole list, which saves memory.

```python
total = sum(n ** 2 for n in range(1, 1001))
print(total)
```

## 6. Generator functions with `yield`

A function that uses `yield` returns values one at a time, pausing between.

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for number in countdown(3):
    print(number)   # 3, 2, 1
```

---

## 🎯 Try these

1. Build a list of cubes with a comprehension.
2. Make a dict mapping numbers 1-5 to their squares.
3. Sum a generator expression without building a list.
4. Write a `yield` generator that gives the first n even numbers.

## ✅ Quick check

- `[... for ...]` list, `{k: v for ...}` dict, `{... for ...}` set.
- `(... for ...)` is a lazy generator.
- `yield` makes a function produce values one at a time.
