# Give a parameter a default of "" to make it optional
def get_full_name(first, last, middle=""):
    if middle:
        full_name = f"{first} {middle} {last}"
    else:
        full_name = f"{first} {last}"
    return full_name.title()


print(get_full_name("aniket", "datta"))
print(get_full_name("rahul", "dravid", "sharad"))
