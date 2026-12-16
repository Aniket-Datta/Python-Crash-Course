# A tiny test runner: run every test in a list and count pass/fail
def multiply(a, b):
    return a * b


def test_multiply_positive():
    assert multiply(3, 4) == 12


def test_multiply_by_zero():
    assert multiply(5, 0) == 0


def test_multiply_negative():
    assert multiply(-2, 3) == -6


def run_tests(tests):
    passed = 0
    failed = 0
    for test in tests:
        try:
            test()
            print("PASS:", test.__name__)
            passed += 1
        except AssertionError:
            print("FAIL:", test.__name__)
            failed += 1
    print(f"{passed} passed, {failed} failed")


if __name__ == "__main__":
    # Functions can be stored in a list and called later
    all_tests = [test_multiply_positive, test_multiply_by_zero, test_multiply_negative]
    run_tests(all_tests)
