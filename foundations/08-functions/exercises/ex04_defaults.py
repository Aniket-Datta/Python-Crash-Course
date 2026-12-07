def greet(name, greeting="Hello"):
    print(greeting + ",", name + "!")


def make_price(amount, currency="USD"):
    return currency + " " + str(amount)


greet("Asha")
greet("Asha", "Welcome")
print(make_price(20))
print(make_price(20, "INR"))
