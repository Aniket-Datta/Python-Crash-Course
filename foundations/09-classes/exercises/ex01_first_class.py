class Dog:
    """A simple dog class."""

    def __init__(self, name, age):
        self.name = name
        self.age = age


dog = Dog("Milo", 3)
print(dog.name)
print(dog.age)
print(type(dog))
