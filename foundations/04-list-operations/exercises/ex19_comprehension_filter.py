# Add "if ..." at the end of a comprehension to keep only some items
evens = [number for number in range(1, 21) if number % 2 == 0]
print(evens)
