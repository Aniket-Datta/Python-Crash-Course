# Look at the middle, then keep only the half that can hold the answer
def binary_search(items, target):
    low = 0
    high = len(items) - 1
    while low <= high:
        middle = (low + high) // 2
        print(f"  checking {items[middle]}")
        if items[middle] == target:
            return middle
        if items[middle] < target:
            low = middle + 1    # look in the right half
        else:
            high = middle - 1   # look in the left half
    return -1


numbers = [3, 8, 15, 20, 42, 57, 91]   # must be sorted
print("42 is at index", binary_search(numbers, 42))   # 4
print("10 is at index", binary_search(numbers, 10))   # -1, not found
