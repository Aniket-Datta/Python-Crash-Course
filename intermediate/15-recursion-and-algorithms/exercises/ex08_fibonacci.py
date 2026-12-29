# Each Fibonacci number is the sum of the two before it
def fibonacci(position):
    if position < 2:   # the first two numbers are 0 and 1
        return position
    return fibonacci(position - 1) + fibonacci(position - 2)


numbers = [fibonacci(position) for position in range(10)]
print(numbers)   # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
