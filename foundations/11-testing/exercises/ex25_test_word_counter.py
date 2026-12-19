# Test a function that returns a dict of word counts, ignoring case
def count_words(sentence):
    counts = {}
    for word in sentence.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def test_counts():
    result = count_words("red blue red green red")
    assert result["red"] == 3
    assert result["blue"] == 1


def test_ignores_case():
    result = count_words("Hi hi HI")
    assert result["hi"] == 3


if __name__ == "__main__":
    test_counts()
    test_ignores_case()
    print("2 tests passed")
