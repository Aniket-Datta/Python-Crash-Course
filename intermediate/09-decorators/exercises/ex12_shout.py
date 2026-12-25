# A decorator can change the value a function returns
from functools import wraps


def shout(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs).upper() + "!"
    return wrapper


@shout
def greet(name):
    return f"good morning {name}"


print(greet("Asha"))   # GOOD MORNING ASHA!
