# We can also use the range() function to tell Python to skip numbers
# in a given range. For example, here’s how we would list the even numbers
# between 1 and 10:

even_num = list(range(2,11,2))
print(even_num)

for even in range(2,11,2):
    print(even)