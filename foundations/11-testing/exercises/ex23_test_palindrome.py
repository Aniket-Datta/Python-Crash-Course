# Test a palindrome checker, including tricky edge cases
def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]


def test_simple_palindrome():
    assert is_palindrome("level") is True


def test_not_palindrome():
    assert is_palindrome("python") is False


def test_mixed_case():
    assert is_palindrome("Madam") is True


def test_empty_string():
    assert is_palindrome("") is True


if __name__ == "__main__":
    test_simple_palindrome()
    test_not_palindrome()
    test_mixed_case()
    test_empty_string()
    print("4 tests passed")
