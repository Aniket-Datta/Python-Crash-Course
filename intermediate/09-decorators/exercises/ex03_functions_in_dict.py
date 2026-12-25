# A dictionary can hold functions, ready to pick by name
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


actions = {"add": add, "subtract": subtract}

choice = "subtract"   # e.g. choice = input("add or subtract? ")
print(choice, actions[choice](10, 4))   # subtract 6
print("add", actions["add"](10, 4))     # add 14
