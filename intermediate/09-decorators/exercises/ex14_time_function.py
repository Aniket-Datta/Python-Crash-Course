# Measure how long a function takes (the time will vary each run)
import time
from functools import wraps


def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()   # a precise clock, in seconds
        result = func(*args, **kwargs)
        seconds = time.perf_counter() - start
        print(f"{func.__name__} took {seconds:.4f} seconds")
        return result
    return wrapper


@timer
def add_up(limit):
    return sum(range(limit))


print(add_up(1_000_000))   # 499999500000
