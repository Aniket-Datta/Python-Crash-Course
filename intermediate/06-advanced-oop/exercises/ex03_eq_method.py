# __eq__ decides what == means for two objects
class Color:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        return self.name == other.name


print(Color("red") == Color("red"))    # True
print(Color("red") == Color("blue"))   # False
