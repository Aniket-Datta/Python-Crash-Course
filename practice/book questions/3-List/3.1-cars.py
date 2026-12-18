cars = ['BMW', 'Audi', 'Maruti', 'Hyundai']

print(cars)

print(cars[0].lower())

print(cars[-1])

print(f"I'll have {cars[0]} in future.")

cars[2] = 'Mahindra'
print(cars)

cars.append('Maruti')
print(cars)

# bike=[]

# bike.append(input("Input 1st bike name : "))
# bike.append(input("Input 2nd bike name : "))
# bike.append(input("Input 3rd bike name : "))

# print(bike)

cars.insert(1, 'Mercedes')
print(cars)

del cars[3]
print(cars)

removed_car = cars.pop()

print(cars)
print("Removed cars : ", removed_car)


cars.remove('Hyundai')
print(cars)