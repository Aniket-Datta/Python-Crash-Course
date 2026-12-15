# Add numbers until the sentinel value 0 appears
# Try this interactively:
# number = int(input("Enter a number (0 to stop): "))

# Runnable example: simulated inputs
inputs = [5, 12, 8, 0, 99]
index = 0
total = 0

while True:
    number = inputs[index]
    index += 1
    print("Enter a number (0 to stop):", number)

    if number == 0:
        break
    total += number

print("Total:", total)
