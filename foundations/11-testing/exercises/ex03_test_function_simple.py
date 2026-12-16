# pytest runs every function whose name starts with test_
def double(n):
    return n * 2


def test_double():
    assert double(4) == 8


if __name__ == "__main__":
    test_double()  # call it yourself to self-check
    print("test_double passed")
