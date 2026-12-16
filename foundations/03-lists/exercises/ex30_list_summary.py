# A full summary of one list
numbers = [40, 10, 30, 20, 50]

print("List:", numbers)
print("Length:", len(numbers))
print("First:", numbers[0])
print("Last:", numbers[-1])
print("Sorted:", sorted(numbers))

copy = numbers[:]
copy.remove(numbers[0])
print("Copy without first item:", copy)
print("Original unchanged:", numbers)
