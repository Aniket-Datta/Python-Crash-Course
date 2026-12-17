# An ElectricCar owns a Battery object
class Battery:
    def __init__(self, size=50):
        self.size = size

    def get_range(self):
        if self.size == 50:
            return 250
        elif self.size == 75:
            return 350
        return 0


class ElectricCar:
    def __init__(self, model):
        self.model = model
        self.battery = Battery()


car = ElectricCar("Nexon EV")
print(f"Range: {car.battery.get_range()} km")

car.battery.size = 75  # upgrade the battery
print(f"Range after upgrade: {car.battery.get_range()} km")
