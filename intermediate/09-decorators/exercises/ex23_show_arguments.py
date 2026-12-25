# args is a tuple of plain values; kwargs is a dictionary of named ones
from functools import wraps


def show_arguments(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("args:", args)
        print("kwargs:", kwargs)
        return func(*args, **kwargs)
    return wrapper


@show_arguments
def book_ticket(name, seat, meal="none"):
    return f"{name} has seat {seat}, meal: {meal}"


print(book_ticket("Asha", 12, meal="veg"))
