# Price by age until "quit", then show the total
# Simulated inputs instead of input():
ages = ["5", "16", "40", "quit"]
index = 0
total = 0

while True:
    entry = ages[index]
    index += 1
    if entry == "quit":
        break

    age = int(entry)
    if age < 6:
        price = 0
    elif age < 18:
        price = 100
    else:
        price = 200

    print(f"Age {age}: Rs {price}")
    total += price

print("Total:", total)
