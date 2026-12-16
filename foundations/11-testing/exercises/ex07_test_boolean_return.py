# A function that returns True/False can be tested directly with assert
def is_even(n):
    return n % 2 == 0


def test_even_returns_true():
    assert is_even(10) is True


def test_odd_returns_false():
    assert is_even(3) is False


if __name__ == "__main__":
    test_even_returns_true()
    test_odd_returns_false()
    print("2 tests passed")
