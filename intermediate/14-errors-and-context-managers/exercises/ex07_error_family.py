# Catching the parent error also catches its children
class ShopError(Exception):
    pass


class SoldOutError(ShopError):
    pass


class UnknownItemError(ShopError):
    pass


stock = {"pen": 5, "bag": 0}


def buy(item):
    if item not in stock:
        raise UnknownItemError(f"No {item} in this shop")
    if stock[item] == 0:
        raise SoldOutError(f"The {item} is sold out")
    print(f"Bought a {item}")


for item in ["pen", "bag", "car"]:
    try:
        buy(item)
    except ShopError as error:   # one except for both
        print(f"{type(error).__name__}: {error}")
