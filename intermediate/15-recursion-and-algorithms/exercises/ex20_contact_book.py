# Sort contacts by name with our own sort, then find one by halving
def sort_by_name(contacts):
    contacts = contacts[:]
    for i in range(1, len(contacts)):
        while i > 0 and contacts[i - 1][0] > contacts[i][0]:
            contacts[i - 1], contacts[i] = contacts[i], contacts[i - 1]
            i -= 1
    return contacts


def find_city(contacts, name, low, high):
    if low > high:   # base case: nothing left to check
        return "not found"
    middle = (low + high) // 2
    if contacts[middle][0] == name:
        return contacts[middle][1]
    if contacts[middle][0] < name:
        return find_city(contacts, name, middle + 1, high)
    return find_city(contacts, name, low, middle - 1)


contacts = [("Ravi", "Pune"), ("Asha", "Kolkata"), ("Meera", "Delhi"), ("Amit", "Mumbai")]
book = sort_by_name(contacts)

for name, city in book:
    print(f"{name:<6} {city}")   # Amit, Asha, Meera, Ravi

for name in ["Meera", "John"]:
    print(f"{name}: {find_city(book, name, 0, len(book) - 1)}")
