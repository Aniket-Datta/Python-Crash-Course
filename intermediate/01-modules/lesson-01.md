# 📦 Module 01 — Modules and Imports

*Reuse code from Python's standard library and from your own files.*

Works on **Windows**, **macOS**, and **Linux**. You only need Python 3.10+.

| Time | Level | You'll learn | You'll use |
|:---:|:---:|:---|:---|
| ~25 min | Intermediate | Importing and organising code | `import`, `from ... import`, `as`, `__name__` |

---

## 1. Why modules?

A **module** is just a `.py` file full of code you can reuse. Python ships with
a large **standard library** of ready-made modules, and you can write your own.

## 2. import a whole module

```python
import math

print(math.sqrt(16))   # 4.0
print(math.pi)         # 3.141592653589793
```

You reach names inside with `module.name`.

## 3. from ... import

Bring specific names straight into your file:

```python
from math import sqrt, pi

print(sqrt(25))   # 5.0
print(pi)
```

## 4. Rename with `as`

```python
import random as rnd
from math import factorial as fact

print(rnd.randint(1, 6))
print(fact(5))   # 120
```

## 5. Handy standard-library modules

| Module | Gives you | Example |
|---|---|---|
| `math` | maths tools | `math.sqrt`, `math.ceil`, `math.floor` |
| `random` | randomness | `random.randint`, `random.choice`, `random.shuffle` |
| `statistics` | averages | `statistics.mean`, `statistics.median` |
| `string` | text constants | `string.ascii_lowercase` |

## 6. Your own module and `__name__`

Any file can be imported. Code guarded by `if __name__ == "__main__":`
runs only when the file is run directly, not when it is imported.

```python
def greet(name):
    return f"Hello, {name}!"

if __name__ == "__main__":
    print(greet("World"))   # runs only on `python thisfile.py`
```

---

## 🎯 Try these

1. Use `math.sqrt` and `math.pi` in one script.
2. Roll a die with `random.randint(1, 6)` five times.
3. Import `mean` from `statistics` and average a list.
4. Write a function and guard a demo call with `if __name__ == "__main__":`.

## ✅ Quick check

- `import math` → reach names as `math.name`.
- `from math import sqrt` → use `sqrt` directly.
- `import x as y` renames on import.
- `__name__ == "__main__"` is True only when the file runs directly.
