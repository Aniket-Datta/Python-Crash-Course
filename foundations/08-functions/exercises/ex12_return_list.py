# A function can return a list
def make_squares(count):
    squares = []
    for number in range(1, count + 1):
        squares.append(number ** 2)
    return squares


print(make_squares(5))
