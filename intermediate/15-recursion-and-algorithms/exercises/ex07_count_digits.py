# number // 10 removes the last digit
def count_digits(number):
    if number < 10:   # only one digit left
        return 1
    return 1 + count_digits(number // 10)


for number in [7, 42, 90210]:
    print(number, "has", count_digits(number), "digit(s)")
