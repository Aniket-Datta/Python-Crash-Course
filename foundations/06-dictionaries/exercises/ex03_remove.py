person = {"name": "Asha", "age": 20, "city": "Pune"}
print("Start:", person)

city = person.pop("city")
print("Popped city:", city)
print("After pop:", person)

del person["age"]
print("After del age:", person)
