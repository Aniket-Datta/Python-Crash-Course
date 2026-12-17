# A method can use another object's attributes
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_to(self, other):
        dx = self.x - other.x
        dy = self.y - other.y
        return (dx ** 2 + dy ** 2) ** 0.5  # ** 0.5 is a square root


a = Point(0, 0)
b = Point(3, 4)
print("Distance:", a.distance_to(b))
