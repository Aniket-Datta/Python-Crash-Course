# __exit__ runs even when the block stops with an error
class Connection:
    def __enter__(self):
        print("Connected")
        return self

    def __exit__(self, error_type, error, traceback):
        print("Disconnected")
        return False   # let the error continue


try:
    with Connection():
        print("Sending...")
        raise ValueError("Bad data")
        print("This line never runs")
except ValueError as error:
    print("Caught after closing:", error)
