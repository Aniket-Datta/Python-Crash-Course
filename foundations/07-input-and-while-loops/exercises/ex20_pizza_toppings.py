# Collect toppings until the user types 'quit'
# Try this interactively:
# topping = input("Add a topping (or 'quit'): ")

# Runnable example: simulated inputs
inputs = ["cheese", "corn", "paneer", "quit"]
index = 0
toppings = []

while True:
    topping = inputs[index]
    index += 1

    if topping == "quit":
        break

    print(f"Adding {topping}.")
    toppings.append(topping)

print("Your pizza has:", toppings)
