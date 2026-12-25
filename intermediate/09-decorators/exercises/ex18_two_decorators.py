# With two decorators, the one nearest the function runs first
from functools import wraps


def add_stars(func):
    @wraps(func)
    def wrapper():
        return f"*{func()}*"
    return wrapper


def add_brackets(func):
    @wraps(func)
    def wrapper():
        return f"[{func()}]"
    return wrapper


@add_stars
@add_brackets
def first():
    return "hi"


@add_brackets
@add_stars
def second():
    return "hi"


print(first())    # *[hi]*  - brackets first, then stars
print(second())   # [*hi*]  - stars first, then brackets
