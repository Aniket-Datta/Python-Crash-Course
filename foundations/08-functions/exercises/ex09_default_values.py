# A default value is used when you leave that argument out
def make_shirt(size="L", message="I love Python"):
    print(f"Making a size {size} shirt that says '{message}'.")


make_shirt()
make_shirt("M")
make_shirt(message="Hello World")
