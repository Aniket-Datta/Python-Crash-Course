# One more layer outside lets a decorator take its own argument
from functools import wraps


def repeat(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                func(*args, **kwargs)
        return wrapper
    return decorator


@repeat(3)
def cheer(team):
    print(f"Go {team}!")


cheer("India")   # printed three times
