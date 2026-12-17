# Two small functions, used together in a table
def c_to_f(c):
    return c * 9 / 5 + 32


def f_to_c(f):
    return (f - 32) * 5 / 9


print("C -> F")
for c in [0, 25, 37, 100]:
    print(f"{c} C = {c_to_f(c)} F")

print("F -> C")
print(f"98.6 F = {round(f_to_c(98.6), 1)} C")  # round to 1 decimal
