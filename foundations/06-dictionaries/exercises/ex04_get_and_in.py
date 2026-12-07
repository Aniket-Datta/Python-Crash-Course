person = {"name": "Asha", "age": 20}

# Safe access with get()
print("City:", person.get("city"))
print("City:", person.get("city", "Unknown"))
print("Name:", person.get("name", "Unknown"))

# Check before using
if "email" in person:
    print("Email:", person["email"])
else:
    print("No email on file.")
