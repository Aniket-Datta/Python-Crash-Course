# Two lists are equal when they have the same items in the same order
def get_squares(count):
    return [n ** 2 for n in range(1, count + 1)]


def test_get_squares():
    assert get_squares(4) == [1, 4, 9, 16]


def test_get_squares_zero():
    assert get_squares(0) == []


if __name__ == "__main__":
    test_get_squares()
    test_get_squares_zero()
    print("2 tests passed")
