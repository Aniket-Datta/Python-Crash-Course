# *numbers collects any number of arguments into a tuple
def add_all(*numbers):
    print("Numbers:", numbers)
    total = 0
    for number in numbers:
        total += number
    return total


print("Total:", add_all(5))
print("Total:", add_all(1, 2, 3, 4))
