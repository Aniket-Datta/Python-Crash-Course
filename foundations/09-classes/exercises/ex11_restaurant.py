class Restaurant:
    def __init__(self, name, cuisine_type):
        self.name = name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe(self):
        print(self.name + " serves " + self.cuisine_type + " cuisine.")

    def open_restaurant(self):
        print(self.name + " is now open!")

    def set_number_served(self, count):
        self.number_served = count

    def increment_number_served(self, count):
        self.number_served += count


place = Restaurant("Spice Garden", "Indian")
place.describe()
place.open_restaurant()
place.set_number_served(10)
place.increment_number_served(25)
print("Served today:", place.number_served)
