# One class using __str__, __eq__, a @property and a class attribute
class Student:
    school = "Code School"          # class attribute, shared by all

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @property
    def average(self):
        return sum(self.marks) / len(self.marks)

    def __str__(self):
        return f"{self.name} at {Student.school}"

    def __eq__(self, other):
        return self.name == other.name


a = Student("Asha", [80, 90, 100])
b = Student("Asha", [70, 70, 70])
print(a)           # Asha at Code School
print(a.average)   # 90.0
print(a == b)      # True  - same name
