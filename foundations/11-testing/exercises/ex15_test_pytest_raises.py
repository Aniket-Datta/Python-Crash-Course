# pytest.raises passes only if the code inside raises that error
# Run with: python3 -m pytest ex15_test_pytest_raises.py
import pytest


def divide(a, b):
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def test_divide():
    assert divide(10, 2) == 5


def test_divide_by_zero_raises():
    with pytest.raises(ValueError):
        divide(1, 0)


if __name__ == "__main__":
    # Running this file directly asks pytest to test it
    raise SystemExit(pytest.main(["-q", __file__]))
