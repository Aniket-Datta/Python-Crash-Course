# The count lives outside the wrapper, so it is kept between calls
from functools import wraps


def count_calls(func):
    count = 0

    @wraps(func)
    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        print(f"{func.__name__} call number {count}")
        return func(*args, **kwargs)
    return wrapper


@count_calls
def wave():
    print("Bye!")


wave()
wave()
wave()
