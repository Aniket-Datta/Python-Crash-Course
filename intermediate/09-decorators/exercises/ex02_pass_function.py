# A function can be passed to another function, which then calls it
def add_ten(number):
    return number + 10


def triple(number):
    return number * 3


def use(func, number):
    return func(number)


print(use(add_ten, 5))   # 15
print(use(triple, 5))    # 15 as well, but worked out differently
print(use(triple, 7))    # 21
