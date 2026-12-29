# Without a base case the function never stops, so Python stops it for us
def forever(number):
    return forever(number + 1)


try:
    forever(1)
except RecursionError:
    print("Too many calls! This function needs a base case.")


def up_to_five(number):
    if number == 5:   # the base case fixes it
        return number
    return up_to_five(number + 1)


print("With a base case:", up_to_five(1))   # 5
