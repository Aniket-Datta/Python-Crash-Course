def format_name(first, last, upper=False):
    name = first + " " + last
    if upper:
        return name.upper()
    return name


print(format_name("Asha", "Patel"))
print(format_name("Asha", "Patel", upper=True))
print(format_name(last="Singh", first="Ben"))
