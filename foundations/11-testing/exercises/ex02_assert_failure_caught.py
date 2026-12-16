# A failing assert raises AssertionError, which try/except can catch
def add(a, b):
    return a + b


def check_wrong_answer():
    try:
        assert add(2, 2) == 5, "expected 5"
    except AssertionError as error:
        return f"Test failed: {error}"
    return "Test passed"


def test_wrong_answer_is_caught():
    # pytest adds extra detail to assert messages, so only check the start
    assert check_wrong_answer().startswith("Test failed: expected 5")


if __name__ == "__main__":
    print(check_wrong_answer())
    test_wrong_answer_is_caught()
    print("The failure was caught, so the program kept running.")
