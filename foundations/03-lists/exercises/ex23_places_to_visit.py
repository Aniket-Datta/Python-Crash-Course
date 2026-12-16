# sorted() and [::-1] give copies; .sort() changes the list for good
places = ["Goa", "Manali", "Jaipur", "Ooty"]

print("Original:", places)
print("Sorted copy:", sorted(places))
print("Reversed copy:", places[::-1])  # [::-1] makes a reversed copy
print("Original again:", places)

places.sort()
print("Sorted for good:", places)
