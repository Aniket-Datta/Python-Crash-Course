# 📖 Lesson 09 — Classes

*Model real things in code with data and behavior bundled together.*

Works on **Windows**, **macOS**, and **Linux**. You only need a terminal and Python 3.10+.

| Time | Level | You'll build | You'll use |
|:---:|:---:|:---:|:---|
| ~35 min | Beginner | A simple class and objects | `class`, `__init__`, attributes, methods, inheritance basics |

---

## 📋 Contents

- [What you need](#-what-you-need)
- [1. What is a class?](#-1-what-is-a-class)
- [2. Create a class and an object](#-2-create-a-class-and-an-object)
- [3. The __init__ method](#-3-the-init-method)
- [4. Attributes: data on an object](#-4-attributes-data-on-an-object)
- [5. Methods: behavior on an object](#-5-methods-behavior-on-an-object)
- [6. Default values and updates](#-6-default-values-and-updates)
- [7. Inheritance basics](#-7-inheritance-basics)
- [8. Put it together](#-8-put-it-together)
- [9. Read the code](#-9-read-the-code)
- [10. When things break](#-10-when-things-break)
- [11. Try these](#-11-try-these)
- [12. Quick check](#-12-quick-check)

---

## 🧰 What you need

- **Python 3.10 or newer**
- **A terminal** - PowerShell, Command Prompt, Terminal, or any shell
- **A plain-text editor** - VS Code, IDLE, Notepad, or your favorite

> [!TIP]
> A class is a blueprint. An object (instance) is a real thing built from that blueprint.

---

## 1. What is a class?

A **class** groups related data and behavior.

- **Data** (attributes): things the object *has* (name, age, color).
- **Behavior** (methods): things the object *does* (greet, roll over, describe).

Think of a `Dog` class as a blueprint. Each dog you create from it is a separate object with its own name and age.

```python
class Dog:
    pass

my_dog = Dog()
print(my_dog)
print(type(my_dog))
```

Output (the memory address will differ on your machine):

```text
<__main__.Dog object at 0x...>
<class '__main__.Dog'>
```

> [!NOTE]
> `pass` means "nothing here yet". It lets you define an empty class.

---

## 2. Create a class and an object

Let's give the dog a name and a way to speak.

```python
class Dog:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(self.name + " says woof!")


my_dog = Dog("Milo")
my_dog.speak()
```

Output:

```text
Milo says woof!
```

- `Dog("Milo")` creates a new `Dog` object.
- `my_dog.speak()` calls a method on that object.

---

## 3. The __init__ method

`__init__` is a special method that runs when you create an object. It sets up the object's starting data.

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age


my_dog = Dog("Milo", 3)
print(my_dog.name)
print(my_dog.age)
```

Output:

```text
Milo
3
```

What `self` means:

- `self` refers to the object being created/used.
- `self.name = name` stores the value on that object.
- You write `self` as the first parameter of methods, but you do not pass it when calling.

> [!WARNING]
> `__init__` has two underscores on each side: `__init__`, not `_init_`.

---

## 4. Attributes: data on an object

**Attributes** are variables that belong to an object.

```python
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year


car = Car("Toyota", "Corolla", 2022)
print(car.make)
print(car.model)
print(car.year)
```

Output:

```text
Toyota
Corolla
2022
```

Each object has its own attribute values:

```python
class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model


car_a = Car("Toyota", "Corolla")
car_b = Car("Honda", "Civic")

print(car_a.make, car_a.model)
print(car_b.make, car_b.model)
```

Output:

```text
Toyota Corolla
Honda Civic
```

---

## 5. Methods: behavior on an object

A **method** is a function inside a class. It usually works with the object's data through `self`.

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def describe(self):
        print(self.name + " is " + str(self.age) + " years old.")

    def sit(self):
        print(self.name + " is sitting.")


my_dog = Dog("Milo", 3)
my_dog.describe()
my_dog.sit()
```

Output:

```text
Milo is 3 years old.
Milo is sitting.
```

Methods can return values too:

```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


rect = Rectangle(5, 3)
print("Area:", rect.area())
```

Output:

```text
Area: 15
```

---

## 6. Default values and updates

Attributes can have default values, and you can change them after the object is created.

```python
class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model
        self.odometer = 0

    def read_odometer(self):
        print("Odometer:", self.odometer, "km")

    def drive(self, km):
        self.odometer += km
        print("Drove", km, "km")


car = Car("Toyota", "Corolla")
car.read_odometer()
car.drive(50)
car.drive(30)
car.read_odometer()
```

Output:

```text
Odometer: 0 km
Drove 50 km
Drove 30 km
Odometer: 80 km
```

You can also update an attribute directly:

```python
class User:
    def __init__(self, name):
        self.name = name
        self.active = True


user = User("Asha")
print(user.active)
user.active = False
print(user.active)
```

Output:

```text
True
False
```

---

## 7. Inheritance basics

**Inheritance** lets a new class reuse and extend an existing class.

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(self.name + " makes a sound.")


class Dog(Animal):
    def speak(self):
        print(self.name + " says woof!")


class Cat(Animal):
    def speak(self):
        print(self.name + " says meow!")


pet = Animal("Generic")
dog = Dog("Milo")
cat = Cat("Luna")

pet.speak()
dog.speak()
cat.speak()
```

Output:

```text
Generic makes a sound.
Milo says woof!
Luna says meow!
```

- `Dog(Animal)` means `Dog` inherits from `Animal`.
- `Dog` and `Cat` reuse `__init__` from `Animal`.
- They provide their own `speak()` method (this is called overriding).

You can also add new methods in the child class:

```python
class Animal:
    def __init__(self, name):
        self.name = name


class Dog(Animal):
    def fetch(self, item):
        print(self.name + " fetches the " + item + "!")


dog = Dog("Milo")
dog.fetch("ball")
```

Output:

```text
Milo fetches the ball!
```

---

## 8. Put it together

This script models a small bank account. Save it as `bank_account.py`, then run it.

```python
# A simple bank account class

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited", amount, "| Balance:", self.balance)

    def withdraw(self, amount):
        if amount > self.balance:
            print("Cannot withdraw", amount, "| Balance:", self.balance)
            return
        self.balance -= amount
        print("Withdrew", amount, "| Balance:", self.balance)

    def summary(self):
        return self.owner + "'s account: " + str(self.balance)


account = BankAccount("Asha", 100)
print(account.summary())
account.deposit(50)
account.withdraw(30)
account.withdraw(200)
print(account.summary())
```

Run it:

| System | Command |
|:---|:---|
| Windows | `python bank_account.py` |
| macOS / Linux | `python3 bank_account.py` |

Expected output:

```text
Asha's account: 100
Deposited 50 | Balance: 150
Withdrew 30 | Balance: 120
Cannot withdraw 200 | Balance: 120
Asha's account: 120
```

---

## 9. Read the code

| Line or idea | What happens |
|:---|:---|
| `class BankAccount:` | Defines a new class |
| `__init__(self, owner, balance=0)` | Runs when an object is created; sets starting attributes |
| `self.owner = owner` | Stores data on the object |
| `deposit(self, amount)` | A method that changes `self.balance` |
| `withdraw` checks `amount > self.balance` | Uses a condition to prevent invalid withdrawals |
| `account = BankAccount("Asha", 100)` | Creates an object (an instance) |
| `account.deposit(50)` | Calls a method on the object |

> [!TIP]
> Methods are just functions that live inside a class and take `self` as the first parameter.

---

## 10. When things break

| Problem | What it usually means | What to do |
|:---|:---|:---|
| `TypeError: __init__() missing 1 required positional argument` | You forgot to pass a required argument when creating the object | Pass all required arguments, e.g. `Dog("Milo", 3)` |
| `AttributeError: 'Dog' object has no attribute 'name'` | Attribute was never set, or name is misspelled | Set it in `__init__` and check spelling |
| `NameError: name 'self' is not defined` | You used `self` outside a method | Use `self` only inside class methods |
| Method does nothing with data | You forgot `self.` when reading/writing an attribute | Use `self.name`, not `name` (unless it's a local) |
| `TypeError: speak() takes 0 positional arguments but 1 was given` | Method is missing the `self` parameter | Define as `def speak(self):` |

Example of a fix:

```python
class Dog:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(self.name + " says woof!")

dog = Dog("Milo")
dog.speak()
```

Output:

```text
Milo says woof!
```

---

## 11. Try these

Do these in a scratch file.

1. Create a `Cat` class with `name` and `age`, and a method that prints a message.
2. Create a `Book` class with `title` and `author`, and a `describe()` method.
3. Add a default attribute like `pages_read = 0` and a method that increases it.
4. Make two objects from the same class and show they have independent data.
5. Create a `Student` class that inherits from a simple `Person` class.

---

## 12. Quick check

<details>
<summary>Show answers</summary>

1. Store `self.name` and `self.age` in `__init__`, then use them in a method.
2. `describe()` can print `self.title + " by " + self.author`.
3. Set `self.pages_read = 0` in `__init__`, then add a method like `self.pages_read += pages`.
4. Create `a = Book(...)` and `b = Book(...)`; changing `a` does not change `b`.
5. `class Student(Person):` and reuse/extend `Person` behavior.

</details>

### You learned

- What a class and an object are
- How `__init__` sets up an object
- How to use attributes and methods with `self`
- How to give defaults and update object state
- The basics of inheritance

**Next up:** Lesson 10 - Files and exceptions.

---

> [!TIP]
> If you have several dictionaries with the same keys and repeated functions to handle them, a class is often a cleaner fit.
