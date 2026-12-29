# The total is the first number plus the total of the rest
def add_up(numbers):
    if not numbers:   # an empty list adds up to 0
        return 0
    return numbers[0] + add_up(numbers[1:])


print(add_up([5, 10, 20, 7]))   # 42
print(add_up([]))               # 0
