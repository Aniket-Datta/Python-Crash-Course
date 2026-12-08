class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age


milo = Dog("Milo", 3)
luna = Dog("Luna", 5)

print(milo.name, "is", milo.age)
print(luna.name, "is", luna.age)

# Each object keeps its own data.
milo.age = 4
print("Milo is now", milo.age)
print("Luna is still", luna.age)
