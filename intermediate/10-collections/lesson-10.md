# 🧮 Module 10 — Collections

*Ready-made containers for counting, grouping and queues.*

Works on **Windows**, **macOS**, and **Linux**. You only need Python 3.10+.

| Time | Level | You'll learn | You'll use |
|:---:|:---:|:---|:---|
| ~30 min | Intermediate | Smarter dictionaries, lists and tuples | `Counter`, `defaultdict`, `deque`, `namedtuple` |

---

## 1. Count things with Counter

`Counter` counts every item for you:

```python
from collections import Counter

votes = ["tea", "coffee", "tea", "milk", "tea"]
counts = Counter(votes)
print(counts["tea"])     # 3
print(counts["juice"])   # 0  - a missing item is 0, not an error
```

It also counts the letters of a string: `Counter("banana")`.

## 2. The most common items

`most_common(n)` returns a list of `(item, count)` tuples, biggest first:

```python
from collections import Counter

counts = Counter("banana")
print(counts.most_common(2))   # [('a', 3), ('n', 2)]
```

## 3. Update, add and subtract

```python
from collections import Counter

monday = Counter(pen=3, book=1)
tuesday = Counter(pen=2, bag=1)

print(monday + tuesday)   # Counter({'pen': 5, 'book': 1, 'bag': 1})
print(monday - tuesday)   # Counter({'pen': 1, 'book': 1})

monday.update(["pen", "ruler"])   # count some more items
print(monday["pen"])              # 4
```

`-` keeps only the counts above zero.

## 4. Group things with defaultdict

A `defaultdict` creates a starting value the first time a key is used:

```python
from collections import defaultdict

groups = defaultdict(list)   # new keys start as an empty list
for name in ["Asha", "Ravi", "Amit"]:
    groups[name[0]].append(name)

print(dict(groups))   # {'A': ['Asha', 'Amit'], 'R': ['Ravi']}
```

Use `defaultdict(int)` to start at 0 and `defaultdict(set)` for unique items.

## 5. Add and remove at both ends with deque

A `deque` (say "deck") is quick at both ends, which makes it a good queue:

```python
from collections import deque

queue = deque(["Asha", "Ravi"])
queue.append("Meera")      # join at the end
print(queue.popleft())     # Asha  - first in, first out
queue.appendleft("John")   # jump to the front
print(list(queue))         # ['John', 'Ravi', 'Meera']
```

`maxlen` keeps only the newest items, and `rotate` moves items around:

```python
from collections import deque

recent = deque(maxlen=3)
for page in ["home", "news", "shop", "cart"]:
    recent.append(page)
print(list(recent))   # ['news', 'shop', 'cart']

recent.rotate(1)      # the last item moves to the front
print(list(recent))   # ['cart', 'news', 'shop']
```

## 6. Name the parts of a tuple with namedtuple

```python
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p.x, p.y)   # 3 4
print(p)          # Point(x=3, y=4)

moved = p._replace(x=10)   # a changed copy; p stays the same
print(moved)               # Point(x=10, y=4)
```

Like any tuple, it cannot be changed after it is made.

---

## 🎯 Try these

1. Count the letters in your name with `Counter`.
2. Group words by their length with `defaultdict(list)`.
3. Make a queue of 3 people and serve the first one.
4. Create a `Book` namedtuple with a title and pages.

## ✅ Quick check

- `Counter` counts; `most_common(n)` gives the top items.
- `defaultdict(list)` groups without checking if the key exists.
- `deque` adds and removes at both ends; `maxlen` drops the oldest.
- `namedtuple` gives tuple values readable names.
