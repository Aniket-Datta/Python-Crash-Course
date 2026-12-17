# Find the biggest of three numbers without using max()
a = 17
b = 42
c = 29

if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

print(f"The largest of {a}, {b}, {c} is {largest}.")
