# 🎁 Module 09 — Decorators

*Add behaviour to a function without changing its code.*

Works on **Windows**, **macOS**, and **Linux**. You only need Python 3.10+.

| Time | Level | You'll learn | You'll use |
|:---:|:---:|:---|:---|
| ~35 min | Intermediate | Wrapping functions | inner functions, `@decorator`, `*args`, `**kwargs`, `functools.wraps` |

---

## 1. Functions are values

You can store a function in a variable or pass it to another function:

```python
def greet():
    print("Hello")

say = greet   # no () - we want the function, not its result
say()         # Hello
```

## 2. A function that returns a function

The inner function remembers the values around it. This is called a **closure**:

```python
def make_multiplier(factor):
    def multiply(number):
        return number * factor
    return multiply

double = make_multiplier(2)
print(double(5))   # 10
```

## 3. Your first decorator

A decorator takes a function and returns a new one that wraps it:

```python
def announce(func):
    def wrapper():
        print("Starting")
        func()
        print("Done")
    return wrapper

@announce
def work():
    print("Working")

work()   # Starting, Working, Done
```

`@announce` is a short way to write `work = announce(work)`.

## 4. Arguments and return values

`*args` and `**kwargs` pass any arguments through. Remember to return the result,
and use `functools.wraps` to keep the function's own name:

```python
from functools import wraps

def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@log_call
def add(a, b):
    return a + b

print(add(2, 3))      # Calling add, then 5
print(add.__name__)   # add  (without wraps it would say wrapper)
```

## 5. Decorators with their own arguments

Add one more layer outside to receive the argument:

```python
from functools import wraps

def repeat(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                func(*args, **kwargs)
        return wrapper
    return decorator

@repeat(3)
def cheer():
    print("Hooray!")

cheer()   # Hooray! three times
```

## 6. Remember values between calls

A dictionary outside the wrapper is kept between calls:

```python
from functools import wraps

def cache(func):
    saved = {}

    @wraps(func)
    def wrapper(number):
        if number not in saved:
            saved[number] = func(number)
        return saved[number]
    return wrapper

@cache
def square(number):
    print("Working it out")
    return number ** 2

print(square(4))   # Working it out, then 16
print(square(4))   # 16  - straight from saved
```

To change a plain number from the inner function, declare it with `nonlocal`:

```python
def make_counter():
    count = 0

    def add_one():
        nonlocal count
        count += 1
        return count
    return add_one

counter = make_counter()
print(counter(), counter())   # 1 2
```

---

## 🎯 Try these

1. Pass a function to another function and call it there.
2. Write a decorator that prints a line before and after a function.
3. Write a decorator that works with any arguments.
4. Write `@repeat(2)` and use it on a greeting.

## ✅ Quick check

- A decorator takes a function and returns a wrapped one.
- `*args, **kwargs` pass arguments through; don't forget `return`.
- `@wraps(func)` keeps the original name.
