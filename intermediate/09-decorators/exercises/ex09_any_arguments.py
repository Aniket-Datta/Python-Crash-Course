# *args and **kwargs let one decorator fit any function
def show_call(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        func(*args, **kwargs)
    return wrapper


@show_call
def greet(name):
    print(f"Hello, {name}")


@show_call
def order(item, quantity=1):
    print(f"{quantity} x {item}")


greet("Asha")
order("tea", quantity=2)
