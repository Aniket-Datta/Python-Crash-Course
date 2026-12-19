# Test a class method with its default and with a custom value
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def give_raise(self, amount=5000):
        self.salary += amount


def test_default_raise():
    employee = Employee("Asha", 50000)
    employee.give_raise()
    assert employee.salary == 55000


def test_custom_raise():
    employee = Employee("Ravi", 50000)
    employee.give_raise(10000)
    assert employee.salary == 60000


if __name__ == "__main__":
    test_default_raise()
    test_custom_raise()
    print("2 tests passed")
