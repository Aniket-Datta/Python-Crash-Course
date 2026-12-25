# The argument of the decorator sets the number of decimal places
from functools import wraps


def round_to(places):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            return round(func(*args, **kwargs), places)
        return wrapper
    return decorator


@round_to(2)
def divide(a, b):
    return a / b


print(divide(10, 3))   # 3.33
print(divide(2, 7))    # 0.29
