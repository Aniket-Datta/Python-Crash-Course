# 🏛 Module 06 — Advanced OOP

*Make your classes cleaner and more Pythonic.*

Works on **Windows**, **macOS**, and **Linux**. You only need Python 3.10+.

| Time | Level | You'll learn | You'll use |
|:---:|:---:|:---|:---|
| ~30 min | Intermediate | Properties, dunders, class members | `@property`, `__str__`, `__eq__`, `@classmethod` |

---

## 1. __str__ and __repr__

`__str__` decides what `print(object)` shows:

```python
class Dog:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Dog named {self.name}"

print(Dog("Milo"))   # Dog named Milo
```

## 2. __eq__ for comparing objects

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

print(Point(1, 2) == Point(1, 2))   # True
```

## 3. @property

A `@property` lets a method be read like an attribute:

```python
class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def area(self):
        return 3.14159 * self.radius ** 2

c = Circle(2)
print(c.area)   # 12.56636  - no () needed
```

## 4. Class attributes vs instance attributes

A **class attribute** is shared by every instance:

```python
class Player:
    count = 0                 # shared by all players

    def __init__(self, name):
        self.name = name      # unique to each player
        Player.count += 1

Player("A")
Player("B")
print(Player.count)   # 2
```

## 5. @classmethod and @staticmethod

```python
class Pizza:
    def __init__(self, toppings):
        self.toppings = toppings

    @classmethod
    def margherita(cls):
        return cls(["cheese", "tomato"])   # alternative constructor

    @staticmethod
    def is_vegetarian(toppings):
        return "pepperoni" not in toppings

p = Pizza.margherita()
print(p.toppings)
print(Pizza.is_vegetarian(p.toppings))   # True
```

---

## 🎯 Try these

1. Add `__str__` to a class so `print` shows a friendly line.
2. Add `__eq__` so two equal objects compare as equal.
3. Add a `@property` that computes a value from attributes.
4. Count instances with a class attribute.

## ✅ Quick check

- `__str__` controls `print`; `__eq__` controls `==`.
- `@property` makes a method read like an attribute.
- Class attributes are shared; `@classmethod` gets `cls`, `@staticmethod` gets neither.
