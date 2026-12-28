# A plain "raise" inside except sends the same error on to the caller
def load_number(text):
    try:
        return int(text)
    except ValueError:
        print(f"Note: could not read {text!r}")
        raise


try:
    load_number("12a")
except ValueError as error:
    print("The caller got it too:", error)
