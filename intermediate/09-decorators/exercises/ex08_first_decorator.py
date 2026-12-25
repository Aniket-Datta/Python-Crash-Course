# @lines wraps greet, so extra lines print around it
def lines(func):
    def wrapper():
        print("-" * 12)
        func()
        print("-" * 12)
    return wrapper


@lines
def greet():
    print("Hello there")


greet()
