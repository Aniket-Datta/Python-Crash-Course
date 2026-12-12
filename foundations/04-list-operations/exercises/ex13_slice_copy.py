# [:] makes a full copy, so changing the copy leaves the original alone
my_foods = ["pizza", "dosa", "pasta"]
friend_foods = my_foods[:]

friend_foods.append("ice cream")

print("My foods:    ", my_foods)
print("Friend foods:", friend_foods)
