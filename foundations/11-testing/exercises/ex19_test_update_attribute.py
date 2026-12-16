# Check an attribute before AND after a method changes it
class Car:
    def __init__(self, make):
        self.make = make
        self.odometer = 0

    def drive(self, km):
        self.odometer += km


def test_drive_updates_odometer():
    car = Car("Tata")
    assert car.odometer == 0    # before
    car.drive(120)
    assert car.odometer == 120  # after


if __name__ == "__main__":
    test_drive_updates_odometer()
    print("1 test passed")
