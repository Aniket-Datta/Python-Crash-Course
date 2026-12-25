# The wrapper must return the result, or the caller gets None
def log(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print("Function finished")
        return result
    return wrapper


@log
def add(a, b):
    return a + b


print(add(2, 3))   # Function finished, then 5
