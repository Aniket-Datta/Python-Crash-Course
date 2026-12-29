# Count how many items each search has to check
def linear_steps(items, target):
    steps = 0
    for item in items:
        steps += 1
        if item == target:
            break
    return steps


def binary_steps(items, target):
    steps = 0
    low = 0
    high = len(items) - 1
    while low <= high:
        steps += 1
        middle = (low + high) // 2
        if items[middle] == target:
            break
        if items[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return steps


numbers = list(range(1, 1001))   # 1 to 1000, already sorted
for target in [1, 700, 1000]:
    print(f"Find {target}: linear {linear_steps(numbers, target)}, "
          f"binary {binary_steps(numbers, target)}")
