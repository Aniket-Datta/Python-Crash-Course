# Four small functions, picked by calculate() based on the operator
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "cannot divide by zero"
    return a / b


def calculate(a, op, b):
    if op == "+":
        return add(a, b)
    elif op == "-":
        return subtract(a, b)
    elif op == "*":
        return multiply(a, b)
    elif op == "/":
        return divide(a, b)
    return "unknown operator"


sums = [(4, "+", 3), (10, "-", 6), (5, "*", 5), (9, "/", 3), (8, "/", 0)]
for a, op, b in sums:
    print(f"{a} {op} {b} = {calculate(a, op, b)}")
