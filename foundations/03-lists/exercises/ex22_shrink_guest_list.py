# Only 2 seats left: remove guests from the end until 2 remain
guests = ["Asha", "Ravi", "Meera", "Dev", "Sana"]

while len(guests) > 2:
    removed = guests.pop()
    print(f"Sorry {removed}, no seat left.")

print("Still coming:", guests)

# Now empty the list completely
del guests[:]
print("Final list:", guests)
