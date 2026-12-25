# wraps copies the original function's name onto the wrapper
from functools import wraps


def plain(func):
    def wrapper():
        func()
    return wrapper


def careful(func):
    @wraps(func)
    def wrapper():
        func()
    return wrapper


@plain
def first():
    print("first")


@careful
def second():
    print("second")


print(first.__name__)    # wrapper - the real name is lost
print(second.__name__)   # second
