# A dictionary value can be a list
pizza = {
    "crust": "thin",
    "toppings": ["cheese", "corn", "paneer"],
}

print(f"You ordered a {pizza['crust']}-crust pizza with:")
for topping in pizza["toppings"]:
    print(f"- {topping}")
