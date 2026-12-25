# The decorator's argument decides which tag goes around the text
from functools import wraps


def tag(name):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            return f"<{name}>{func(*args, **kwargs)}</{name}>"
        return wrapper
    return decorator


@tag("b")
def title(text):
    return text


@tag("i")
def note(text):
    return text


print(title("Python"))    # <b>Python</b>
print(note("Read me"))    # <i>Read me</i>
