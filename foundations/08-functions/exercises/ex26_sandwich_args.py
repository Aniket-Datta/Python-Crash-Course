# *items collects however many toppings are passed
def make_sandwich(*items):
    print("Making a sandwich with:")
    for item in items:
        print(f"- {item}")


make_sandwich("cheese")
make_sandwich("ham", "lettuce")
make_sandwich("egg", "tomato", "onion", "mayo")
