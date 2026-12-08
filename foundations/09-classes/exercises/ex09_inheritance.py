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


animals = [Animal("Creature"), Dog("Milo"), Cat("Luna")]
for animal in animals:
    animal.speak()
