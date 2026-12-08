for value in ["42", "abc"]:
    try:
        number = int(value)
    except ValueError:
        print(value, "-> invalid")
    else:
        print(value, "-> converted to", number)
    finally:
        print("checked:", value)
