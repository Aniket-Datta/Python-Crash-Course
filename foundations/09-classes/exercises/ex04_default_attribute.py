class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer = 0

    def description(self):
        return str(self.year) + " " + self.make + " " + self.model

    def read_odometer(self):
        print("Odometer:", self.odometer, "km")


car = Car("Toyota", "Corolla", 2022)
print(car.description())
car.read_odometer()
