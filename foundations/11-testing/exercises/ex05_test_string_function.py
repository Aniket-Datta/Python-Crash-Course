# Test a string function with normal input and messy MiXeD case input
def get_full_name(first, last):
    full_name = f"{first} {last}"
    return full_name.title()


def test_normal_name():
    assert get_full_name("aniket", "datta") == "Aniket Datta"


def test_mixed_case_name():
    assert get_full_name("aNiKeT", "DATTA") == "Aniket Datta"


if __name__ == "__main__":
    test_normal_name()
    test_mixed_case_name()
    print("2 tests passed")
