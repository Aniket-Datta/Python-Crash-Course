# Order of parameters: normal, then default, then *args, then **kwargs
def make_pizza(size, crust="thin", *toppings, **extras):
    print(f"Making a {size}-inch {crust}-crust pizza with:")
    for topping in toppings:
        print(f"- {topping}")
    for key, value in extras.items():
        print(f"({key}: {value})")


make_pizza(12, "thick", "cheese", "corn", delivery="yes", spicy="medium")
