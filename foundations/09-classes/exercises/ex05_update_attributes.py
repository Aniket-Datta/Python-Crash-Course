class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model
        self.odometer = 0

    def read_odometer(self):
        print("Odometer:", self.odometer, "km")

    def update_odometer(self, km):
        if km >= self.odometer:
            self.odometer = km
        else:
            print("You can't roll back an odometer!")

    def drive(self, km):
        if km > 0:
            self.odometer += km


car = Car("Toyota", "Corolla")
car.read_odometer()
car.update_odometer(100)
car.read_odometer()
car.drive(50)
car.read_odometer()
car.update_odometer(20)
