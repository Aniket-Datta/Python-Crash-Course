# Test a returned dictionary: check its keys and its values
def build_person(first, last, age):
    return {"first": first.title(), "last": last.title(), "age": age}


def test_build_person_keys():
    person = build_person("asha", "kapoor", 22)
    assert "first" in person
    assert "last" in person
    assert "age" in person


def test_build_person_values():
    person = build_person("asha", "kapoor", 22)
    assert person["first"] == "Asha"
    assert person["age"] == 22


if __name__ == "__main__":
    test_build_person_keys()
    test_build_person_values()
    print("2 tests passed")
