# Test each calculator function, including dividing by zero
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def divide(a, b):
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(10, 4) == 6


def test_divide():
    assert divide(9, 3) == 3


def test_divide_by_zero():
    try:
        divide(1, 0)
    except ValueError:
        return
    assert False, "expected ValueError"


if __name__ == "__main__":
    test_add()
    test_subtract()
    test_divide()
    test_divide_by_zero()
    print("4 tests passed")
