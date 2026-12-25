# Two decorators together: one with an argument, one without
from functools import wraps


def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper


def repeat(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(times)]
        return wrapper
    return decorator


@log_call
@repeat(2)
def make_label(item, price):
    return f"{item}: Rs {price:.2f}"


labels = make_label("Pen", price=10)   # logged once, made twice
print(labels)                          # ['Pen: Rs 10.00', 'Pen: Rs 10.00']
print(make_label.__name__)             # make_label
