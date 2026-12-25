# The wrapper catches the error, so the function stays simple
from functools import wraps


def no_crash(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ZeroDivisionError:
            print("Cannot divide by zero")
            return None
    return wrapper


@no_crash
def divide(a, b):
    return a / b


print(divide(10, 4))   # 2.5
print(divide(10, 0))   # the message, then None
