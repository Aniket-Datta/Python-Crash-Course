# **options collects any extra details into a dictionary
def make_car(maker, model, **options):
    car = {"maker": maker, "model": model}
    for key, value in options.items():
        car[key] = value
    return car


car = make_car("tata", "nexon", color="blue", sunroof=True, year=2024)
print(car)
