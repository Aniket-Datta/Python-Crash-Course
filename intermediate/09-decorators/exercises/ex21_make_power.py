# Each new function remembers its own exponent
def make_power(exponent):
    def power(number):
        return number ** exponent
    return power


square = make_power(2)
cube = make_power(3)

print(square(5))   # 25
print(cube(5))     # 125
