# Floats aren't always exact, so compare with round()
def cart_total(prices):
    return sum(prices)


def test_cart_total():
    prices = [10.10, 20.20, 5.05]
    assert round(cart_total(prices), 2) == 35.35


def test_empty_cart():
    assert cart_total([]) == 0


if __name__ == "__main__":
    test_cart_total()
    test_empty_cart()
    print("2 tests passed")
