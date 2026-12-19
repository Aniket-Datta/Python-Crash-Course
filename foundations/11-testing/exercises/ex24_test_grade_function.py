# Test the function right at the boundaries, where bugs hide
def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 40:
        return "C"
    else:
        return "F"


def test_boundary_40():
    assert get_grade(39) == "F"
    assert get_grade(40) == "C"


def test_boundary_60():
    assert get_grade(59) == "C"
    assert get_grade(60) == "B"


def test_boundary_90():
    assert get_grade(89) == "B"
    assert get_grade(90) == "A"


if __name__ == "__main__":
    test_boundary_40()
    test_boundary_60()
    test_boundary_90()
    print("3 tests passed")
