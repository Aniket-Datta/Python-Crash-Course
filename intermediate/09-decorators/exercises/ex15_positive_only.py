# A decorator can check the argument before calling the function
from functools import wraps


def positive_only(func):
    @wraps(func)
    def wrapper(number):
        if number < 0:
            print(f"{number} refused: use a positive number")
            return None
        return func(number)
    return wrapper


@positive_only
def square_root(number):
    return number ** 0.5


print(square_root(25))   # 5.0
print(square_root(-4))   # refused, then None
