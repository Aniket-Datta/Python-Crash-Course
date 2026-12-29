# Check the items one by one until we find the right one
def linear_search(items, target):
    for index, item in enumerate(items):
        if item == target:
            return index
    return -1   # we looked at everything and did not find it


names = ["Ravi", "Asha", "Meera", "Amit"]
print(linear_search(names, "Meera"))   # 2
print(linear_search(names, "John"))    # -1
