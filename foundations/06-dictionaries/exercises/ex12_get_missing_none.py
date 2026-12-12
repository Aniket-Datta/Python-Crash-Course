# get(key) with no default gives None for a missing key
settings = {"theme": "dark"}

print(settings.get("font_size"))  # None
# settings["font_size"]  <- this would crash with KeyError
