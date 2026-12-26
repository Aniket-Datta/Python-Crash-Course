# 🗂 Module 11 — Dataclasses

*Write classes that hold data without the repeated code.*

Works on **Windows**, **macOS**, and **Linux**. You only need Python 3.10+.

| Time | Level | You'll learn | You'll use |
|:---:|:---:|:---|:---|
| ~30 min | Intermediate | Shorter data classes and type hints | `@dataclass`, `field`, `__post_init__`, `asdict`, `replace` |

---

## 1. Your first dataclass

`@dataclass` writes `__init__`, `__repr__` and `__eq__` for you:

```python
from dataclasses import dataclass

@dataclass
class Book:
    title: str
    pages: int

book = Book("Dune", 412)
print(book)                        # Book(title='Dune', pages=412)
print(book == Book("Dune", 412))   # True
```

`title: str` is a **type hint**. It tells the reader what to expect, but Python
does not check it when the program runs.

## 2. Default values

Fields with a default must come after the fields without one:

```python
from dataclasses import dataclass

@dataclass
class Drink:
    name: str
    size: str = "small"

print(Drink("Tea"))                    # Drink(name='Tea', size='small')
print(Drink("Coffee", size="large"))   # Drink(name='Coffee', size='large')
```

## 3. Lists need default_factory

A list cannot be a plain default. `field(default_factory=list)` gives every
object its own new list:

```python
from dataclasses import dataclass, field

@dataclass
class Cart:
    owner: str
    items: list = field(default_factory=list)

a = Cart("Asha")
b = Cart("Ravi")
a.items.append("pen")
print(a.items, b.items)   # ['pen'] []
```

## 4. Methods and properties still work

```python
from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float
    quantity: int = 1

    @property
    def total(self):
        return self.price * self.quantity

print(Product("Pen", 10.0, 3).total)   # 30.0
```

## 5. Check or compute values in __post_init__

`__post_init__` runs right after the object is created:

```python
from dataclasses import dataclass, field

@dataclass
class Rectangle:
    width: int
    height: int
    area: int = field(init=False)   # worked out, not passed in

    def __post_init__(self):
        if self.width <= 0 or self.height <= 0:
            raise ValueError("Sides must be positive")
        self.area = self.width * self.height

print(Rectangle(4, 3).area)   # 12
```

## 6. Frozen and sortable dataclasses

`frozen=True` stops changes, and `order=True` lets you sort by the fields in order:

```python
from dataclasses import dataclass, FrozenInstanceError

@dataclass(frozen=True)
class Point:
    x: int
    y: int

try:
    Point(1, 2).x = 5
except FrozenInstanceError:
    print("Cannot change a frozen object")

@dataclass(order=True)
class Score:
    marks: int
    name: str

print(sorted([Score(90, "Asha"), Score(75, "Ravi")])[0].name)   # Ravi
```

## 7. Copy and convert

```python
from dataclasses import dataclass, asdict, replace

@dataclass
class User:
    name: str
    city: str

asha = User("Asha", "Kolkata")
print(asdict(asha))                  # {'name': 'Asha', 'city': 'Kolkata'}
print(replace(asha, city="Delhi"))   # User(name='Asha', city='Delhi')
print(User(**{"name": "Ravi", "city": "Pune"}))   # build one from a dictionary
```

---

## 🎯 Try these

1. Make a `Movie` dataclass with a title and a year, and print one.
2. Give a field a default value.
3. Add a list field with `default_factory`.
4. Turn an object into a dictionary with `asdict`.

## ✅ Quick check

- `@dataclass` writes `__init__`, `__repr__` and `__eq__`.
- Use `field(default_factory=list)` for list defaults.
- `__post_init__` is the place to check values.
- `frozen=True` blocks changes; `replace` makes a changed copy.
