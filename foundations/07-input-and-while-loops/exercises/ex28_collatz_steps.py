# Collatz: if even halve it, if odd do 3n+1; count steps to reach 1
n = 6
steps = 0
print(n)

while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    print(n)
    steps += 1

print(f"Reached 1 in {steps} steps.")
