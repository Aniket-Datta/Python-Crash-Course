# Positional arguments are matched by ORDER
def describe_city(city, country):
    print(f"{city} is in {country}.")


describe_city("Kolkata", "India")
describe_city("India", "Kolkata")  # wrong order gives a silly result
