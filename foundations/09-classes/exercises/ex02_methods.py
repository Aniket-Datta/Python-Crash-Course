class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sit(self):
        print(self.name + " is sitting.")

    def roll_over(self):
        print(self.name + " rolled over!")


dog = Dog("Milo", 3)
dog.sit()
dog.roll_over()
