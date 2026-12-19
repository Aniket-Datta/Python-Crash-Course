# A fixture builds a fresh object for each test that asks for it
import pytest


class Cart:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)


def make_cart():
    cart = Cart()
    cart.add("apple")
    return cart


@pytest.fixture
def cart():
    return make_cart()


def test_cart_has_one_item(cart):
    assert len(cart.items) == 1


def test_cart_add_more(cart):
    cart.add("banana")
    assert cart.items == ["apple", "banana"]


if __name__ == "__main__":
    # Script mode: call the helper directly instead of using the fixture
    c = make_cart()
    assert len(c.items) == 1
    c.add("banana")
    assert c.items == ["apple", "banana"]
    print("2 tests passed")
