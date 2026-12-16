# Test what a method returns AND what it changes (its side effect)
class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1
        return self.count


def test_increment_returns_new_value():
    counter = Counter()
    assert counter.increment() == 1


def test_increment_changes_count():
    counter = Counter()
    counter.increment()
    counter.increment()
    assert counter.count == 2


if __name__ == "__main__":
    test_increment_returns_new_value()
    test_increment_changes_count()
    print("2 tests passed")
