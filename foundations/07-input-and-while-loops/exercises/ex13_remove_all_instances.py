# remove() deletes only the first match, so loop until none are left
pets = ["dog", "cat", "dog", "fish", "cat", "cat"]
print(pets)

while "cat" in pets:
    pets.remove("cat")

print(pets)
