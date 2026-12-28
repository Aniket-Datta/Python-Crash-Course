# 🛡 Module 14 — Errors and Context Managers

*Make your own errors, and clean up even when things go wrong.*

Works on **Windows**, **macOS**, and **Linux**. You only need Python 3.10+.

| Time | Level | You'll learn | You'll use |
|:---:|:---:|:---|:---|
| ~35 min | Intermediate | Custom errors and safe clean-up | `raise`, `else`, `finally`, `__enter__`, `__exit__`, `contextlib` |

---

## 1. Raise and catch errors

`raise` stops the function and reports a problem. One `except` can catch several types:

```python
def share(total, people):
    if total < 0:
        raise ValueError("Total cannot be negative")
    return total / people

for total, people in [(100, 4), (-5, 2), (100, 0)]:
    try:
        print(share(total, people))
    except (ValueError, ZeroDivisionError) as error:
        print("Problem:", error)
```

## 2. else and finally

- `else` runs only if there was **no** error.
- `finally` runs **every** time.

```python
try:
    number = int("42")
except ValueError:
    print("Not a number")
else:
    print("Got", number)
finally:
    print("Finished")
```

## 3. Make your own error

An error is a class that inherits from `Exception`. It can carry extra data:

```python
class LowBalanceError(Exception):
    def __init__(self, missing):
        super().__init__(f"You need Rs {missing} more")
        self.missing = missing

try:
    raise LowBalanceError(50)
except LowBalanceError as error:
    print(error)           # You need Rs 50 more
    print(error.missing)   # 50
```

If you don't need extra data, the body can be just `pass`.

## 4. Error families

Catching a parent class also catches its children:

```python
class ShopError(Exception):
    pass

class SoldOutError(ShopError):
    pass

try:
    raise SoldOutError("No pens left")
except ShopError as error:
    print(type(error).__name__, "-", error)   # SoldOutError - No pens left
```

## 5. Pass errors on

`raise ... from error` turns one error into a clearer one and remembers the
first in `__cause__`. A plain `raise` inside `except` sends the same error on:

```python
def read_age(text):
    try:
        return int(text)
    except ValueError as error:
        raise ValueError(f"{text!r} is not an age") from error

try:
    read_age("ten")
except ValueError as error:
    print(error)             # 'ten' is not an age
    print(error.__cause__)   # the first error
```

## 6. Your own with block

`with` calls `__enter__` at the start and `__exit__` at the end, even after an error:

```python
class Door:
    def __enter__(self):
        print("Open")
        return self

    def __exit__(self, error_type, error, traceback):
        print("Close")
        return False   # False lets an error continue, True hides it

with Door():
    print("Walk in")   # Open, Walk in, Close
```

## 7. The short way: contextmanager

Everything before `yield` is the start, everything after it is the end.
`finally` makes sure the end always runs:

```python
from contextlib import contextmanager

@contextmanager
def section(title):
    print(f"--- {title} ---")
    try:
        yield
    finally:
        print("--- end ---")

with section("Menu"):
    print("Tea and coffee")
```

Write `yield value` to hand something to `with ... as name`.

## 8. Ready-made helpers

```python
import io
from contextlib import redirect_stdout, suppress

with suppress(ValueError):   # ignore this one error type
    int("abc")
print("Still running")

output = io.StringIO()
with redirect_stdout(output):   # catch printed text
    print("hidden")
print("Caught:", output.getvalue().strip())   # Caught: hidden
```

---

## 🎯 Try these

1. Write a function that raises `ValueError` for a negative age.
2. Make your own `TooYoungError` and catch it.
3. Write a class that prints a line when a `with` block starts and ends.
4. Do the same with `@contextmanager`.

## ✅ Quick check

- Your own errors inherit from `Exception`.
- Catching a parent error also catches its children.
- `finally` and `__exit__` run even when something fails.
- `@contextmanager` needs one `yield`, best inside `try` / `finally`.
