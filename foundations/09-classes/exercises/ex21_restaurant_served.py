# Track how many customers a restaurant has served
class Restaurant:
    def __init__(self, name):
        self.name = name
        self.number_served = 0

    def set_served(self, number):
        self.number_served = number

    def increment_served(self, extra):
        self.number_served += extra


place = Restaurant("Spice Hut")
print(place.number_served)

place.set_served(50)
print(place.number_served)

place.increment_served(12)
print(place.number_served)
