values = ["10", "0", "abc", "5"]

for value in values:
    try:
        number = int(value)
        result = 100 / number
        print(value, "->", result)
    except ValueError:
        print(value, "-> not a number")
    except ZeroDivisionError:
        print(value, "-> cannot divide by zero")
