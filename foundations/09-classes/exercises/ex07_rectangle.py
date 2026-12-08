class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def describe(self):
        print(f"{self.width}x{self.height} area={self.area()} perimeter={self.perimeter()}")


rect = Rectangle(5, 3)
rect.describe()
print("Area:", rect.area())
print("Perimeter:", rect.perimeter())
