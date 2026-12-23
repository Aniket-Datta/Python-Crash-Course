# Filter and transform in one comprehension: squares of the even numbers
result = [n ** 2 for n in range(1, 11) if n % 2 == 0]
print(result)   # [4, 16, 36, 64, 100]
