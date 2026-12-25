# Save each result in a dictionary so repeated calls skip the work
from functools import wraps


def cache(func):
    saved = {}

    @wraps(func)
    def wrapper(number):
        if number not in saved:
            saved[number] = func(number)
        return saved[number]
    return wrapper


@cache
def cube(number):
    print(f"Working out {number} cubed")
    return number ** 3


print(cube(3))   # works it out, then 27
print(cube(3))   # 27 straight away
print(cube(4))   # works it out, then 64
