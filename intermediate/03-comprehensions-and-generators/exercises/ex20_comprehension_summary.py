# One script using a list, a dict and a generator comprehension
numbers = range(1, 6)

squares_list = [n ** 2 for n in numbers]
squares_dict = {n: n ** 2 for n in numbers}
squares_sum = sum(n ** 2 for n in numbers)  # generator expression

print("List:", squares_list)
print("Dict:", squares_dict)
print("Sum: ", squares_sum)
