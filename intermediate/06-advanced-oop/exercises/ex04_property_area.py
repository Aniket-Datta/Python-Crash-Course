# A @property is read like an attribute, with no ()
class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def area(self):
        return 3.14159 * self.radius ** 2


c = Circle(2)
print(c.area)   # 12.56636
