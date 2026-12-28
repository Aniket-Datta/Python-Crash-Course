# "raise ... from error" gives a clearer error and remembers the first one
class SettingsError(Exception):
    pass


def get_setting(settings, name):
    try:
        return settings[name]
    except KeyError as error:
        raise SettingsError(f"Setting {name!r} is missing") from error   # !r adds quotes


settings = {"theme": "dark"}
print(get_setting(settings, "theme"))   # dark

try:
    get_setting(settings, "language")
except SettingsError as error:
    print("Error:", error)
    print("Caused by:", type(error.__cause__).__name__)   # KeyError
