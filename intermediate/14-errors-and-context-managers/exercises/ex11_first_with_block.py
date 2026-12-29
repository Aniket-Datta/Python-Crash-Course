# with calls __enter__ at the start and __exit__ at the end
class Shop:
    def __enter__(self):
        print("Shop opens")
        return self

    def __exit__(self, error_type, error, traceback):
        print("Shop closes")
        return False


with Shop():
    print("Selling tea")   # printed between the other two lines
