# Text must be converted to numbers before adding (else it joins as text)
a = int("12")
b = int("7")
c = float("3.5")

total = a + b + c
print("Total:", total)
print(type(total))
