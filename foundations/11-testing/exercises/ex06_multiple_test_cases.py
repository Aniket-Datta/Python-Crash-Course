# Many small tests in one file: each one checks just one thing
def is_even(n):
    return n % 2 == 0


def test_even_number():
    assert is_even(4)


def test_odd_number():
    assert not is_even(7)


def test_zero_is_even():
    assert is_even(0)


def test_negative_even():
    assert is_even(-2)


if __name__ == "__main__":
    test_even_number()
    test_odd_number()
    test_zero_is_even()
    test_negative_even()
    print("4 tests passed")
