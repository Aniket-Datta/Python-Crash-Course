# Each test makes its own fresh object, so tests can't affect each other
class ShoppingCart:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)


def test_cart_starts_empty():
    cart = ShoppingCart()
    assert cart.items == []


def test_cart_add_item():
    cart = ShoppingCart()
    cart.add("apple")
    assert cart.items == ["apple"]


if __name__ == "__main__":
    test_cart_add_item()
    test_cart_starts_empty()  # still passes: it got a brand-new cart
    print("2 tests passed")
