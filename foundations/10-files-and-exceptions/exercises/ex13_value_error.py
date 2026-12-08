value = "hello"
try:
    number = int(value)
    print(number)
except ValueError:
    print("Not a valid integer:", value)
