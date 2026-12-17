# Return three values at once as a tuple, then unpack them
def list_stats(numbers):
    low = min(numbers)
    high = max(numbers)
    average = sum(numbers) / len(numbers)
    return low, high, average


scores = [40, 85, 60, 95, 70]
low, high, average = list_stats(scores)

print("Lowest:", low)
print("Highest:", high)
print("Average:", average)
