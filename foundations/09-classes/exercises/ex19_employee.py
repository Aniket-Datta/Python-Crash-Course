class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi, I'm {self.name} and I'm {self.age} years old.")


class Employee(Person):
    def __init__(self, name, age, role):
        super().__init__(name, age)
        self.role = role

    def introduce(self):
        print(f"Hi, I'm {self.name}, {self.age}, and I work as a {self.role}.")


p = Person("Asha", 24)
e = Employee("Ben", 30, "developer")
p.introduce()
e.introduce()
