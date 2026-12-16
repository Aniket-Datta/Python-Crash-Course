# Put the program's steps in main(), and run main() only when this
# file is run directly (not when another file imports it).
def greet(name):
    return f"Hello, {name}!"


def add(a, b):
    return a + b


def main():
    print(greet("Aniket"))
    print("2 + 3 =", add(2, 3))


if __name__ == "__main__":
    main()
