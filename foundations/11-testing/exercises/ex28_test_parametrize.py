# @pytest.mark.parametrize runs the same test for several input/expected pairs
import pytest


def double(n):
    return n * 2


CASES = [(2, 4), (0, 0), (-3, -6), (10, 20)]


@pytest.mark.parametrize("value, expected", CASES)
def test_double(value, expected):
    assert double(value) == expected


if __name__ == "__main__":
    # Script mode: loop the same pairs by hand
    for value, expected in CASES:
        assert double(value) == expected
    print(f"{len(CASES)} cases passed")
