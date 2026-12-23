# full_name is computed from first and last each time it is read
class Person:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property
    def full_name(self):
        return f"{self.first} {self.last}"


p = Person("Ada", "Lovelace")
print(p.full_name)   # Ada Lovelace
