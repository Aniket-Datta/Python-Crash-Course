# 5! means 5 * 4 * 3 * 2 * 1
def factorial(number):
    if number <= 1:
        return 1
    return number * factorial(number - 1)


print("Recursion:", factorial(5))   # 120

# Check the answer with a normal loop
result = 1
for number in range(1, 6):
    result *= number
print("Loop:     ", result)         # 120
