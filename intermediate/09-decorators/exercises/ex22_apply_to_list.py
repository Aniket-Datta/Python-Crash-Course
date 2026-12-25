# The same loop can do different jobs, depending on the function passed in
def apply_to_all(func, items):
    return [func(item) for item in items]


def double(number):
    return number * 2


print(apply_to_all(double, [1, 2, 3]))               # [2, 4, 6]
print(apply_to_all(len, ["tea", "coffee", "milk"]))  # [3, 6, 4]
print(apply_to_all(str, [1, 2, 3]))                  # ['1', '2', '3']
