# A generator function uses yield to give one value at a time
def countdown(n):
    while n > 0:
        yield n
        n -= 1


for number in countdown(5):
    print(number)
