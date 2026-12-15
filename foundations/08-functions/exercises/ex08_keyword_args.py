# Keyword arguments are matched by NAME, so order doesn't matter
def describe_pet(animal, name):
    print(f"I have a {animal} named {name}.")


describe_pet(animal="cat", name="Milo")
describe_pet(name="Bruno", animal="dog")
