class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        return (self.celsius * 9 / 5) + 32

    def to_kelvin(self):
        return self.celsius + 273.15

    def update(self, celsius):
        self.celsius = celsius
        print("Updated to", self.celsius, "C")


temp = Temperature(0)
print("C:", temp.celsius)
print("F:", temp.to_fahrenheit())
print("K:", temp.to_kelvin())
temp.update(100)
print("F:", temp.to_fahrenheit())
