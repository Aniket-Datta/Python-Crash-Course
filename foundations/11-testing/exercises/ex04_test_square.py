# Test the normal case AND the edge cases (zero, negative)
def square(n):
    return n * n


def test_square_positive():
    assert square(3) == 9


def test_square_zero():
    assert square(0) == 0


def test_square_negative():
    assert square(-4) == 16


if __name__ == "__main__":
    test_square_positive()
    test_square_zero()
    test_square_negative()
    print("3 tests passed")
