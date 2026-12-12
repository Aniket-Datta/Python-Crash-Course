# == checks if two strings are exactly the same, and case matters
car = "Audi"

print(car == "Audi")          # True
print(car == "audi")          # False: capital A vs small a
print(car.lower() == "audi")  # True: compare after lowering
