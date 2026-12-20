# Code under the __main__ guard runs only when this file is run directly
def greet(name):
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet("World"))
