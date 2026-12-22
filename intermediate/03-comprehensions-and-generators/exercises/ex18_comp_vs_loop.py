# The same list built two ways: a loop and a comprehension
numbers = range(1, 6)

# With a loop
loop_result = []
for n in numbers:
    loop_result.append(n * 3)

# With a comprehension
comp_result = [n * 3 for n in numbers]

print("Loop: ", loop_result)
print("Comp: ", comp_result)
print("Same?", loop_result == comp_result)
