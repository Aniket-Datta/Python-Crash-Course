# init=False means: don't ask for this field, we will work it out
from dataclasses import dataclass, field


@dataclass
class Rectangle:
    width: int
    height: int
    area: int = field(init=False)

    def __post_init__(self):
        self.area = self.width * self.height


room = Rectangle(4, 3)       # only width and height are passed in
print(room)                  # Rectangle(width=4, height=3, area=12)
print("Area:", room.area)    # Area: 12
