# __str__ decides what print() shows for an object
class Dog:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Dog named {self.name}"


print(Dog("Milo"))   # Dog named Milo
