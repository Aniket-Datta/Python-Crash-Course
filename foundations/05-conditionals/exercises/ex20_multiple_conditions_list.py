# Loop over requests and check each one against what's available
available_toppings = ["cheese", "onion", "corn", "paneer", "olives"]
requested_toppings = ["corn", "pineapple", "paneer"]

for topping in requested_toppings:
    if topping in available_toppings:
        print(f"Adding {topping}.")
    else:
        print(f"Sorry, we don't have {topping}.")

print("Your pizza is ready!")
