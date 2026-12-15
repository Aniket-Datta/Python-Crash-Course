# Pass a whole list to a function and loop through it inside
def greet_users(names):
    for name in names:
        print(f"Hello, {name.title()}!")


usernames = ["asha", "ravi", "meera"]
greet_users(usernames)
