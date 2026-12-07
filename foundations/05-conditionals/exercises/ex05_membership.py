available_toppings = ["mushrooms", "olives", "peppers", "onions"]
requested = "olives"

if requested in available_toppings:
    print("Adding " + requested + ".")
else:
    print("Sorry, we don't have " + requested + ".")

requested = "pineapple"
if requested not in available_toppings:
    print(requested + " is not available.")
