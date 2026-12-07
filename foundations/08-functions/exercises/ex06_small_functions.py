def is_even(number):
    return number % 2 == 0


def total(numbers):
    result = 0
    for number in numbers:
        result += number
    return result


print("4 is even:", is_even(4))
print("7 is even:", is_even(7))
print("Total:", total([10, 20, 30, 40]))
