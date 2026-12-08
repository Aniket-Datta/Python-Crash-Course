class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)
        print("Added grade:", grade)

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def report(self):
        avg = self.average()
        print(f"{self.name}: grades={self.grades} average={avg:.1f}")


student = Student("Asha")
student.add_grade(85)
student.add_grade(92)
student.add_grade(78)
student.report()
