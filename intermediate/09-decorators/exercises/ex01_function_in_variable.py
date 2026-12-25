# Without (), a function is a value you can store in a variable
def greet():
    print("Hello!")


say = greet   # no () - we want the function, not its result
say()         # Hello!
