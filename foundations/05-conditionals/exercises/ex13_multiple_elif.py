# Many elif branches: ticket price depends on age
age = 67

if age < 4:
    price = 0
elif age < 18:
    price = 100
elif age < 65:
    price = 250
else:
    price = 120

print(f"Age {age}: ticket costs Rs {price}.")
