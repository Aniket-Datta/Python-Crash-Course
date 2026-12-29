# 2 to the power of 5 is 2 * (2 to the power of 4), and so on
def power(base, exponent):
    if exponent == 0:   # anything to the power of 0 is 1
        return 1
    return base * power(base, exponent - 1)


print(power(2, 5))   # 32
print(power(5, 3))   # 125
print(power(9, 0))   # 1
