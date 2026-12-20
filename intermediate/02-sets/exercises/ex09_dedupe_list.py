# set() removes duplicates; sorted() turns it back into an ordered list
names = ["asha", "ravi", "asha", "meera", "ravi", "dev"]
unique = sorted(set(names))

print("Unique names:", unique)
