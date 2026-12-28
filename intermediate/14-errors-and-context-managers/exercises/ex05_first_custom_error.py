# Your own error is a class that inherits from Exception
class TooYoungError(Exception):
    pass


def buy_ticket(age):
    if age < 18:
        raise TooYoungError("You must be 18 or older")
    print("Ticket sold")


for age in [21, 15]:
    try:
        buy_ticket(age)
    except TooYoungError as error:
        print("Sorry:", error)
