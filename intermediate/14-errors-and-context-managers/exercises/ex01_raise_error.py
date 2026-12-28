# raise stops the function and reports the problem to the caller
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return f"Age {age} is fine"


for age in [20, -3]:
    try:
        print(check_age(age))
    except ValueError as error:
        print("Error:", error)
