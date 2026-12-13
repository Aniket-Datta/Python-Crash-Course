# % gives the remainder: an even number has remainder 0 when divided by 2
# Try this interactively:
# number = int(input("Enter a number: "))

# Runnable example:
number_text = "17"
number = int(number_text)
print("Enter a number:", number_text)

if number % 2 == 0:
    print(f"{number} is even.")
else:
    print(f"{number} is odd.")
