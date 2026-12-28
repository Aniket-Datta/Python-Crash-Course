# Put the error types in a tuple to treat them the same way
prices = {"pen": "10", "bag": "free"}

for item in ["pen", "bag", "ruler"]:
    try:
        print(f"{item}: Rs {int(prices[item])}")
    except (KeyError, ValueError) as error:
        # bag: not a number (ValueError), ruler: not in the dictionary (KeyError)
        print(f"{item}: no price ({type(error).__name__})")
