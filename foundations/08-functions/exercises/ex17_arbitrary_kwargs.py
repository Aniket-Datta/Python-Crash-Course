# **info collects any extra keyword arguments into a dictionary
def build_profile(first, last, **info):
    info["first_name"] = first
    info["last_name"] = last
    return info


profile = build_profile("aniket", "datta", city="Kolkata", language="Python")
print(profile)
