# Check that an error IS raised, using try/except (no pytest needed)
def set_age(age):
    if age < 0:
        raise ValueError("age cannot be negative")
    return age


def test_negative_age_raises():
    try:
        set_age(-5)
    except ValueError:
        return  # good: the error happened
    assert False, "expected ValueError"


if __name__ == "__main__":
    test_negative_age_raises()
    print("ValueError was raised as expected")
