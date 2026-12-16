# Edge cases: the "empty" inputs that often break code
def count_items(items):
    return len(items)


def shout(text):
    return text.upper() + "!"


def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def test_empty_list():
    assert count_items([]) == 0


def test_empty_string():
    assert shout("") == "!"


def test_average_of_nothing_is_zero():
    assert average([]) == 0


def test_zero_value():
    assert average([0, 0]) == 0


if __name__ == "__main__":
    test_empty_list()
    test_empty_string()
    test_average_of_nothing_is_zero()
    test_zero_value()
    print("4 tests passed")
