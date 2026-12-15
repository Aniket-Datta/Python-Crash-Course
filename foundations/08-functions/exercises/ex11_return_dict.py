# A function can build a dictionary and return it
def build_person(first, last, age=None):
    person = {"first": first, "last": last}
    if age:
        person["age"] = age
    return person


print(build_person("asha", "kapoor"))
print(build_person("ravi", "menon", age=27))
