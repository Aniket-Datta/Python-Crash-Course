# A shop inventory changing step by step
inventory = {"apples": 20, "bananas": 12, "mangoes": 5}
print("Start:", inventory)

# Sell some fruit
inventory["apples"] -= 8
inventory["mangoes"] -= 5
print("After sales:", inventory)

# Restock bananas
inventory["bananas"] += 10
print("After restock:", inventory)

# Mangoes sold out, so remove them
del inventory["mangoes"]
print("After removing sold-out:", inventory)
