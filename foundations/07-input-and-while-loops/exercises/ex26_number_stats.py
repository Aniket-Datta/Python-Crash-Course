# Read numbers until the sentinel -1, then show some stats
# Simulated inputs instead of input():
inputs = [8, 3, 10, 5, -1]
index = 0
numbers = []

while True:
    number = inputs[index]
    index += 1
    if number == -1:
        break
    numbers.append(number)

print("Numbers:", numbers)
print("Count:", len(numbers))
print("Sum:", sum(numbers))
print("Max:", max(numbers))
print("Average:", sum(numbers) / len(numbers))
