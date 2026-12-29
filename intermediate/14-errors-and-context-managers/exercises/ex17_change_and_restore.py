# Change a setting for a short time, then always put it back
from contextlib import contextmanager

settings = {"theme": "light"}


@contextmanager
def temporary_theme(new_theme):
    old_theme = settings["theme"]
    settings["theme"] = new_theme
    try:
        yield
    finally:
        settings["theme"] = old_theme


print("Before:", settings["theme"])       # light
with temporary_theme("dark"):
    print("Inside:", settings["theme"])   # dark
print("After: ", settings["theme"])       # light
