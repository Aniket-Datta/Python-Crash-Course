# A generator expression uses () and makes values one at a time (saves memory)
total = sum(n ** 2 for n in range(1, 1001))
print("Sum of squares 1-1000:", total)
