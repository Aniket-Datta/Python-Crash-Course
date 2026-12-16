# Create an object, then check its attributes were set correctly
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age


def test_dog_attributes():
    dog = Dog("Bruno", 3)
    assert dog.name == "Bruno"
    assert dog.age == 3


if __name__ == "__main__":
    test_dog_attributes()
    print("1 test passed")
