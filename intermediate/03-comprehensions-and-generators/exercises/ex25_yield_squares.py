# A generator yields squares one at a time
def squares(n):
    for i in range(1, n + 1):
        yield i ** 2


print(list(squares(5)))   # [1, 4, 9, 16, 25]
