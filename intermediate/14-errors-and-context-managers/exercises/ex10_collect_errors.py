# Collect every problem instead of stopping at the first one
def check_name(form):
    if not form["name"]:
        raise ValueError("Name is empty")


def check_age(form):
    if form["age"] < 0:
        raise ValueError("Age cannot be negative")


def check_email(form):
    if "@" not in form["email"]:
        raise ValueError("Email needs an @")


def find_problems(form):
    problems = []
    for check in [check_name, check_age, check_email]:
        try:
            check(form)
        except ValueError as error:
            problems.append(str(error))
    return problems


good = {"name": "Asha", "age": 20, "email": "asha@example.com"}
bad = {"name": "", "age": 20, "email": "ravi.example.com"}

print("Good form:", find_problems(good))   # []
print("Bad form: ", find_problems(bad))    # 2 problems
