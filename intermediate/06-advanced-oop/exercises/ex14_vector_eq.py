# __eq__ compares objects by their components
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y


print(Vector(1, 2) == Vector(1, 2))   # True
print(Vector(1, 2) == Vector(2, 1))   # False
