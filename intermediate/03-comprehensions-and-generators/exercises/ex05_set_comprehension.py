# A set comprehension builds a set (unique values)
names = ["asha", "amit", "ravi", "aarti"]
first_letters = {name[0] for name in names}  # name[0] is the first letter
print(sorted(first_letters))  # sorted for tidy output
