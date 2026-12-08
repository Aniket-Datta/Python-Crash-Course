class Animal:
    def __init__(self, name):
        self.name = name

    def describe(self):
        print("Animal named", self.name)


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def describe(self):
        print(self.name + " is a " + self.breed + ".")

    def fetch(self, item):
        print(self.name + " fetches the " + item + "!")


dog = Dog("Milo", "Labrador")
dog.describe()
dog.fetch("ball")
