# Count the calls and stop once the limit is reached
from functools import wraps


def limit(most):
    def decorator(func):
        used = 0

        @wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal used
            if used >= most:
                print("No tries left")
                return None
            used += 1
            return func(*args, **kwargs)
        return wrapper
    return decorator


@limit(2)
def guess(number):
    print(f"You guessed {number}")


guess(4)
guess(7)
guess(9)   # No tries left
