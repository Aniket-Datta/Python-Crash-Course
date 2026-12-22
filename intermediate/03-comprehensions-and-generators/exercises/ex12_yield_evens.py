# Yield the first n even numbers, one at a time
def first_evens(n):
    number = 2
    count = 0
    while count < n:
        yield number
        number += 2
        count += 1


print(list(first_evens(5)))  # list() pulls all the values out
