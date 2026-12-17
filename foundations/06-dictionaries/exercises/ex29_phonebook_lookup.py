# get(name) returns None when the name is missing, so we can check it
phonebook = {"asha": "98765", "ravi": "91234"}
names_to_find = ["asha", "meera", "ravi"]

for name in names_to_find:
    number = phonebook.get(name)
    if number:
        print(f"{name.title()}: {number}")
    else:
        print(f"{name.title()}: not found")
