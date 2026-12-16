# Test both ways of calling: with and without the optional argument
def get_full_name(first, last, middle=""):
    if middle:
        full_name = f"{first} {middle} {last}"
    else:
        full_name = f"{first} {last}"
    return full_name.title()


def test_first_last_name():
    assert get_full_name("janis", "joplin") == "Janis Joplin"


def test_first_middle_last_name():
    assert get_full_name("wolfgang", "mozart", "amadeus") == "Wolfgang Amadeus Mozart"


if __name__ == "__main__":
    test_first_last_name()
    test_first_middle_last_name()
    print("2 tests passed")
