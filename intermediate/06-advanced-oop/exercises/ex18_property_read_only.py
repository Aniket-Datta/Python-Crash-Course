# A property with no setter is read-only and recomputed each time
class Square:
    def __init__(self, side):
        self.side = side

    @property
    def area(self):
        return self.side ** 2


s = Square(5)
print(s.area)   # 25
s.side = 6
print(s.area)   # 36  - recomputed from the new side
