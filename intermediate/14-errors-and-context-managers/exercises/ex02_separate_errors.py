# Each except block handles its own type of error
def divide_100_by(text):
    try:
        print(100 / int(text))
    except ValueError:
        print(f"'{text}' is not a number")
    except ZeroDivisionError:
        print("You cannot divide by zero")


# In a real program: text = input("Divide 100 by: ")
for text in ["4", "abc", "0"]:
    divide_100_by(text)
