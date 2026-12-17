# A child class that adds its own data and method
class Restaurant:
    def __init__(self, name):
        self.name = name

    def describe(self):
        print(f"{self.name} is open!")


class IceCreamStand(Restaurant):
    def __init__(self, name, flavors):
        super().__init__(name)  # super() runs the parent __init__
        self.flavors = flavors

    def show_flavors(self):
        print("Flavors available:")
        for flavor in self.flavors:
            print(f"- {flavor}")


stand = IceCreamStand("Cool Scoops", ["vanilla", "mango", "choco"])
stand.describe()
stand.show_flavors()
