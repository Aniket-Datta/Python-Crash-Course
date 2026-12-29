# Start the clock in __enter__ and read it in __exit__ (time will vary)
import time


class Timer:
    def __enter__(self):
        self.start = time.perf_counter()   # a precise clock, in seconds
        return self

    def __exit__(self, error_type, error, traceback):
        seconds = time.perf_counter() - self.start
        print(f"Took {seconds:.4f} seconds")
        return False


with Timer():
    total = 0
    for number in range(200_000):   # 200_000 is the same as 200000
        total += number
    print("Total:", total)
