# The function calls itself with a smaller number until it reaches 0
def countdown(number):
    if number == 0:         # base case: stop here
        print("Go!")
        return
    print(number)
    countdown(number - 1)   # smaller step


countdown(5)
