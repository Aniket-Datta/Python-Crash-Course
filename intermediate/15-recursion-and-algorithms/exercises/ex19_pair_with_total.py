# Start at both ends of a sorted list and move towards the middle
def find_pair(numbers, target):
    left = 0
    right = len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return numbers[left], numbers[right]
        if total < target:
            left += 1    # we need a bigger number
        else:
            right -= 1   # we need a smaller number
    return None


prices = [10, 25, 40, 55, 80]    # must be sorted
print(find_pair(prices, 95))     # (40, 55)
print(find_pair(prices, 200))    # None
